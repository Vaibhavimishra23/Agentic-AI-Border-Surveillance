
from config import GRID_WIDTH, GRID_HEIGHT
from environment import Environment
from astar import AStar
from uav import UAV
from mission_state import MissionState
from yolo_mission_bridge import detections_to_events
from agentic_coordinator import AgenticCoordinator
from mission_graph import create_mission_graph


def main():

    # 1. Create simulation environment
    environment = Environment(GRID_WIDTH, GRID_HEIGHT)

    obstacles = [
        (5, 2), (5, 3), (5, 4), (5, 5), (5, 6),
        (10, 6), (10, 7), (10, 8), (10, 9),
        (14, 3), (14, 4), (14, 5),
        (15, 5), (16, 5)
    ]

    environment.add_obstacles(obstacles)

    planner = AStar(environment)

    # 2. Initialize UAVs
    uavs = [
        UAV("UAV-1", (2, 3), 90),
        UAV("UAV-2", (15, 3), 75),
        UAV("UAV-3", (10, 20), 40)
    ]

    # 3. Initialize mission components
    mission_state = MissionState(uavs)

    coordinator = AgenticCoordinator(uavs, planner)

    # 4. Create LangGraph workflow
    mission_graph = create_mission_graph(
        coordinator,
        planner,
        mission_state,
        environment
    )

    # 5. Default events if YOLO generates no valid events
    default_events = [
        {
            "event": "Investigate suspicious activity",
            "target": (26, 25),
            "priority": 2
        },
        {
            "event": "Investigate movement",
            "target": (4, 24),
            "priority": 3
        }
    ]

    # 6. Run YOLO detection
    from yolo_integration import events as yolo_detections

    print("\n========== YOLO TO MISSION EVENTS ==========")

    events = detections_to_events(yolo_detections)

    if not events:
        print("No valid YOLO mission events generated.")
        print("Using default mission events.")
        events = default_events
    else:
        print("YOLO generated", len(events), "mission events.")

    # 7. Process events through LangGraph
    for event_index, event_data in enumerate(events):

        print("\n========== SURVEILLANCE EVENT",
              event_index + 1, "==========")

        print("Event:", event_data["event"])
        print("Target:", event_data["target"])
        print("Priority:", event_data["priority"])

        result = mission_graph.invoke({
            "event_data": event_data
        })

        print("\n--- EVENT RESULT ---")

        print("Mission status:", result.get("status"))
        print("Selected UAV:", result.get("selected_uav"))
        print("Planned route:", result.get("path"))
        print("Steps taken:", result.get("steps_taken"))

    # 8. Display final mission state
    print("\n========== FINAL MISSION STATE ==========")

    mission_state.show_state()


if __name__ == "__main__":
    main()
