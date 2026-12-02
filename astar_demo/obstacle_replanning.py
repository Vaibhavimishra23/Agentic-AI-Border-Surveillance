
from config import GRID_WIDTH, GRID_HEIGHT
from environment import Environment
from astar import AStar
from uav import UAV


def main():
    environment = Environment(GRID_WIDTH, GRID_HEIGHT)

    planner = AStar(environment)

    uav = UAV("UAV-1", (2, 3), 90)
    target = (12, 3)

    # Find the initial route
    path, visited = planner.find_path(uav.position, target)

    if path is None:
        print("No initial path found.")
        return

    print("--- INITIAL MISSION ---")
    print("Start:", uav.position)
    print("Target:", target)
    print("Initial path:", path)

    uav.assign_path(path)

    # Move the UAV three steps
    print("\n--- UAV MOVEMENT ---")

    for _ in range(3):
        uav.move_one_step()

    print("UAV state:", uav)

    # A new obstacle appears directly ahead
    obstacle = (7, 3)
    environment.add_obstacle(*obstacle)

    print("\n--- NEW OBSTACLE DETECTED ---")
    print("Obstacle position:", obstacle)

    # Pause the current route
    uav.path = []
    uav.status = "AVAILABLE"

    # Calculate a new route from the UAV's current position
    new_path, visited = planner.find_path(uav.position, target)

    if new_path is None:
        print("No alternative path found.")
        return

    print("\n--- REPLANNING ---")
    print("New route:", new_path)

    uav.assign_path(new_path)

    # Execute the new route
    while uav.status == "ON_MISSION":
        uav.move_one_step()

    print("\n--- FINAL RESULT ---")
    print("UAV state:", uav)
    print("Total distance travelled:", uav.distance_travelled)

    if uav.position == target:
        print("Mission completed successfully!")
    else:
        print("Mission failed.")


if __name__ == "__main__":
    main()
