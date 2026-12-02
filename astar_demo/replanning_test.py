
from config import GRID_WIDTH, GRID_HEIGHT
from environment import Environment
from astar import AStar
from uav import UAV


def main():
    environment = Environment(GRID_WIDTH, GRID_HEIGHT)

    obstacles = [
        (5, 2), (5, 3), (5, 4), (5, 5), (5, 6),
        (10, 6), (10, 7), (10, 8), (10, 9),
        (14, 3), (14, 4), (14, 5),
        (15, 5), (16, 5)
    ]

    environment.add_obstacles(obstacles)
    planner = AStar(environment)

    uavs = [
        UAV("UAV-1", (2, 3), 90),
        UAV("UAV-2", (15, 3), 75),
        UAV("UAV-3", (10, 20), 40)
    ]

    # Initial event
    target = (26, 25)
    priority = 1

    print("\n--- INITIAL MISSION ---")
    print("Target:", target)

    # Select a UAV for the initial event
    best_uav = None
    best_path = None
    best_score = float("-inf")

    for uav in uavs:
        path, visited = planner.find_path(uav.position, target)

        if path is None:
            continue

        distance = len(path) - 1

        if uav.battery < distance:
            continue

        score = uav.battery - distance + priority * 20

        print(f"{uav.uav_id}: Score={score}")

        if score > best_score:
            best_score = score
            best_uav = uav
            best_path = path

    if best_uav is None:
        print("No suitable UAV found.")
        return

    print("Selected:", best_uav.uav_id)
    best_uav.assign_path(best_path)

    # Move the selected UAV a few steps
    print("\n--- INITIAL MOVEMENT ---")

    for _ in range(5):
        if best_uav.status != "ON_MISSION":
            break
        best_uav.move_one_step()

    print("UAV state:", best_uav)

    # A new, higher-priority event arrives
    new_target = (4, 24)
    new_priority = 3

    print("\n--- NEW HIGH-PRIORITY EVENT ---")
    print("New target:", new_target)
    print("New priority:", new_priority)

    # For this first test, pause the old mission
    best_uav.path = []
    best_uav.status = "AVAILABLE"

    print("Previous mission paused for replanning.")

    # Re-evaluate all available UAVs for the new event
    new_best_uav = None
    new_best_path = None
    new_best_score = float("-inf")

    for uav in uavs:
        if uav.status != "AVAILABLE":
            continue

        path, visited = planner.find_path(uav.position, new_target)

        if path is None:
            continue

        distance = len(path) - 1

        if uav.battery < distance:
            print(uav.uav_id, "has insufficient battery.")
            continue

        score = uav.battery - distance + new_priority * 20

        print(
            f"{uav.uav_id}: Battery={uav.battery}%, "
            f"Distance={distance}, Score={score}"
        )

        if score > new_best_score:
            new_best_score = score
            new_best_uav = uav
            new_best_path = path

    if new_best_uav is None:
        print("No suitable UAV for the new event.")
        return

    print("\nCoordinator selected:", new_best_uav.uav_id)
    new_best_uav.assign_path(new_best_path)

    print("\n--- NEW MISSION EXECUTION ---")

    while new_best_uav.status == "ON_MISSION":
        new_best_uav.move_one_step()

    print(new_best_uav)
    print("Distance travelled:", new_best_uav.distance_travelled)

    if new_best_uav.position == new_target:
        print("New mission completed successfully!")
    else:
        print("New mission did not reach the target.")


if __name__ == "__main__":
    main()
