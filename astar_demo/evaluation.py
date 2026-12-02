
import time
import csv

from config import GRID_WIDTH, GRID_HEIGHT
from environment import Environment
from astar import AStar
from uav import UAV
from agentic_coordinator import AgenticCoordinator


TRIALS = 10

OBSTACLES = [
    (5, 2), (5, 3), (5, 4), (5, 5), (5, 6),
    (10, 6), (10, 7), (10, 8), (10, 9),
    (14, 3), (14, 4), (14, 5),
    (15, 5), (16, 5)
]


# Five different mission scenarios
SCENARIOS = [
    {
        "event": "Investigate detected pedestrian",
        "target": (10, 15),
        "priority": 3,
        "object": "pedestrian",
        "confidence": 0.522
    },
    {
        "event": "Investigate detected truck",
        "target": (12, 10),
        "priority": 2,
        "object": "truck",
        "confidence": 0.434
    },
    {
        "event": "Investigate detected pedestrian",
        "target": (11, 7),
        "priority": 3,
        "object": "pedestrian",
        "confidence": 0.400
    },
    {
        "event": "Investigate movement",
        "target": (25, 25),
        "priority": 3,
        "object": "movement",
        "confidence": 0.800
    },
    {
        "event": "Investigate detected activity",
        "target": (3, 24),
        "priority": 2,
        "object": "activity",
        "confidence": 0.750
    }
]


def create_uavs():

    return [
        UAV("UAV-1", (2, 3), 90),
        UAV("UAV-2", (15, 3), 75),
        UAV("UAV-3", (10, 20), 40)
    ]


def run_evaluation(method, trial):

    completed_missions = 0
    total_distance = 0
    total_decision_time = 0
    fallback_count = 0
    decision_count = 0

    print("\n================================")
    print(method, "- TRIAL", trial)
    print("================================")

    for scenario_number, event_data in enumerate(SCENARIOS, start=1):

        print("\n--- SCENARIO", scenario_number, "---")
        print("Mission:", event_data["event"])
        print("Target:", event_data["target"])

        # Each scenario starts with a fresh environment and UAV fleet
        environment = Environment(GRID_WIDTH, GRID_HEIGHT)
        environment.add_obstacles(OBSTACLES)

        planner = AStar(environment)
        uavs = create_uavs()

        coordinator = AgenticCoordinator(uavs, planner)

        context = coordinator.prepare_mission_context(event_data)

        start_time = time.perf_counter()

        if method == "AGENTIC":

            decision = coordinator.select_best_uav(context)

            if (
                decision is not None
                and decision.get("reasoning")
                == "Selected using Python fallback algorithm."
            ):
                fallback_count += 1

        else:

            # Rule-based UAV selection
            decision = None
            best_score = float("-inf")

            priority = event_data["priority"]

            for uav_data in context["uavs"]:

                if not coordinator.is_uav_feasible(uav_data):
                    continue

                score = (
                    uav_data["battery"]
                    - uav_data["distance"]
                    + (priority * 20)
                )

                if score > best_score:

                    best_score = score

                    decision = {
                        "selected_uav": uav_data["uav_id"],
                        "score": score
                    }

        decision_time = time.perf_counter() - start_time

        total_decision_time += decision_time
        decision_count += 1

        print("Decision time:", round(decision_time, 3), "seconds")

        if decision is None:

            print("No suitable UAV available.")
            continue

        selected_uav = None

        for uav in uavs:

            if uav.uav_id == decision["selected_uav"]:
                selected_uav = uav
                break

        if selected_uav is None:

            print("Selected UAV could not be found.")
            continue

        print("Selected UAV:", selected_uav.uav_id)

        # Plan route using A*
        path, visited = planner.find_path(
            selected_uav.position,
            event_data["target"]
        )

        if path is None:

            print("No valid route found.")
            continue

        selected_uav.assign_path(path)

        distance_before = selected_uav.distance_travelled

        # Simulate outbound mission
        while selected_uav.status == "ON_MISSION":
            selected_uav.move_one_step()

        travelled = (
            selected_uav.distance_travelled - distance_before
        )

        total_distance += travelled

        if selected_uav.position == event_data["target"]:

            completed_missions += 1

            print("Mission completed.")
            print("Distance travelled:", travelled)
            print("Remaining battery:", selected_uav.battery)

        else:

            print("Mission failed.")

    total_missions = len(SCENARIOS)

    completion_rate = (
        completed_missions / total_missions
    ) * 100

    average_decision_time = (
        total_decision_time / decision_count
        if decision_count > 0 else 0
    )

    average_distance = (
        total_distance / completed_missions
        if completed_missions > 0 else 0
    )

    fallback_rate = (
        (fallback_count / decision_count) * 100
        if decision_count > 0 else 0
    )

    return {
        "trial": trial,
        "method": method,
        "completed": completed_missions,
        "total": total_missions,
        "completion_rate": completion_rate,
        "total_distance": total_distance,
        "average_distance_per_completed_mission": average_distance,
        "average_decision_time": average_decision_time,
        "fallback_count": fallback_count,
        "fallback_rate": fallback_rate
    }


def main():

    all_results = []

    for trial in range(1, TRIALS + 1):

        rule_result = run_evaluation("RULE-BASED", trial)
        all_results.append(rule_result)

        agentic_result = run_evaluation("AGENTIC", trial)
        all_results.append(agentic_result)

    # Save individual trial results
    filename = "evaluation_scenario_results_10_trials.csv"

    fieldnames = [
        "trial",
        "method",
        "completed",
        "total",
        "completion_rate",
        "total_distance",
        "average_distance_per_completed_mission",
        "average_decision_time",
        "fallback_count",
        "fallback_rate"
    ]

    with open(filename, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(all_results)

    # Calculate average results
    print("\n================================")
    print("OVERALL AVERAGE RESULTS")
    print("================================")

    for method in ["RULE-BASED", "AGENTIC"]:

        method_results = [
            result for result in all_results
            if result["method"] == method
        ]

        avg_completion = sum(
            r["completion_rate"] for r in method_results
        ) / len(method_results)

        avg_distance = sum(
            r["total_distance"] for r in method_results
        ) / len(method_results)

        avg_mission_distance = sum(
            r["average_distance_per_completed_mission"]
            for r in method_results
        ) / len(method_results)

        avg_time = sum(
            r["average_decision_time"] for r in method_results
        ) / len(method_results)

        avg_fallback = sum(
            r["fallback_count"] for r in method_results
        ) / len(method_results)

        avg_fallback_rate = sum(
            r["fallback_rate"] for r in method_results
        ) / len(method_results)

        print("\n", method)
        print("Average completion rate:", round(avg_completion, 2), "%")
        print("Average total distance:", round(avg_distance, 2))
        print(
            "Average distance per completed mission:",
            round(avg_mission_distance, 2)
        )
        print("Average decision time:", round(avg_time, 3), "seconds")
        print("Average fallback count:", round(avg_fallback, 2))
        print("Average fallback rate:", round(avg_fallback_rate, 2), "%")

    print("\nResults saved to:", filename)


if __name__ == "__main__":
    main()
