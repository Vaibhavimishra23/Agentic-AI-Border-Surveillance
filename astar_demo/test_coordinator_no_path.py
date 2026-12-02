
from config import GRID_WIDTH, GRID_HEIGHT
from environment import Environment
from astar import AStar
from uav import UAV
from agentic_coordinator import AgenticCoordinator

# Create environment
environment = Environment(GRID_WIDTH, GRID_HEIGHT)

# Create planner
planner = AStar(environment)

# Create a complete vertical obstacle wall
obstacles = []

for y in range(GRID_HEIGHT):
    obstacles.append((10, y))

environment.add_obstacles(obstacles)

# Create UAVs on the left side of the wall
uavs = [
    UAV("UAV-1", (2, 3), 90),
    UAV("UAV-2", (5, 5), 90),
    UAV("UAV-3", (8, 8), 90)
]

# Create coordinator
coordinator = AgenticCoordinator(uavs, planner)

# Mission target on the other side of the wall
event = {
    "event": "Investigate detected pedestrian",
    "target": (20, 15),
    "priority": 3,
    "object": "pedestrian",
    "confidence": 0.87
}

# Prepare mission context
context = coordinator.prepare_mission_context(event)

print("\n--- UAV FEASIBILITY ---")

for uav_data in context["uavs"]:
    print(
        uav_data["uav_id"],
        "| Outbound distance:",
        uav_data["distance"],
        "| Return distance:",
        uav_data["return_distance"]
    )

# Ask coordinator to select a UAV
decision = coordinator.select_best_uav(context)

print("\n--- COORDINATOR DECISION ---")
print(decision)

# Verify result
if decision is None:
    print("\nTEST PASSED: No UAV assigned because no valid route exists.")
else:
    print("\nTEST FAILED: An unsuitable UAV was selected.")