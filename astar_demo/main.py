from config import (
    GRID_WIDTH,
    GRID_HEIGHT,
    START,
    GOAL
)

from environment import Environment
from astar import AStar
from uav import UAV
from mission_state import MissionState


def display_grid(environment, path, start, goal):

    path_set = set(path) if path else set()

    print("\nA* UAV PATH PLANNING\n")

    for y in range(environment.height - 1, -1, -1):

        row = ""

        for x in range(environment.width):

            position = (x, y)

            if position == start:
                row += " S "

            elif position == goal:
                row += " G "

            elif position in environment.obstacles:
                row += " # "

            elif position in path_set:
                row += " * "

            else:
                row += " . "

        print(row)

    print("\nLegend:")
    print("S = UAV Start")
    print("G = Mission Target")
    print("# = Obstacle")
    print("* = A* Path")
    print(". = Free Space")


def main():

    # Create environment
    environment = Environment(
        GRID_WIDTH,
        GRID_HEIGHT
    )

    # Create obstacles
    obstacles = [
        (5, 2),
        (5, 3),
        (5, 4),
        (5, 5),
        (5, 6),

        (10, 6),
        (10, 7),
        (10, 8),
        (10, 9),

        (14, 3),
        (14, 4),
        (14, 5),
        (15, 5),
        (16, 5)
    ]

    environment.add_obstacles(obstacles)

    # Create A* planner
    planner = AStar(environment)

uavs = [
    UAV("UAV-1", (2, 3), 90),
    UAV("UAV-2", (15, 3), 75),
    UAV("UAV-3", (10, 20), 40)
]
mission_state = MissionState(uavs)

    # Find path
path, visited = planner.find_path(
        START,
        GOAL
    )

    # Display result
if path:

        print("Path found successfully!")

        print("\nStart:", START)
        print("Goal :", GOAL)

        print(
            "Path length:",
            len(path)
        )

        print(
            "Nodes explored:",
            len(visited)
        )

        print("\nPath:")

        print(" → ".join(
            str(position)
            for position in path
        ))

        display_grid(
            environment,
            path,
            START,
            GOAL
        )
        print("\n--- UAV MOVEMENT SIMULATION ---")

        uav.assign_path(path)

        while uav.status == "ON_MISSION":
            uav.move_one_step()

        print(uav)
        print("Distance travelled:", uav.distance_travelled)

        if best_uav.position == target:
         print("Mission completed successfully!")
        else:
         print("Mission did not reach the target.")

        mission_state.show_state()


