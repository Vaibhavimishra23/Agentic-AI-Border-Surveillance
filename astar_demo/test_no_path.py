
from config import GRID_WIDTH, GRID_HEIGHT
from environment import Environment
from astar import AStar

# Create environment
environment = Environment(GRID_WIDTH, GRID_HEIGHT)

# Create planner
planner = AStar(environment)

# Define start and target
start = (2, 3)
target = (20, 15)

# Create a complete vertical obstacle wall
obstacles = []

for y in range(GRID_HEIGHT):
    obstacles.append((10, y))

environment.add_obstacles(obstacles)

print("\n--- NO PATH TEST ---")

print("Start:", start)
print("Target:", target)
print("Obstacle wall created at x = 10")

# Find path
path, visited_nodes = planner.find_path(start, target)

print("\n--- A* RESULT ---")
print("Path:", path)
print("Visited nodes:", len(visited_nodes))

# Verify result
if path is None or len(path) == 0:
    print("\nTEST PASSED: No valid path found.")
else:
    print("\nTEST FAILED: A path was found.")