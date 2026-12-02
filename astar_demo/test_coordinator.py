from config import GRID_WIDTH, GRID_HEIGHT
from environment import Environment
from astar import AStar
from uav import UAV
from agentic_coordinator import AgenticCoordinator

# Create environment
environment = Environment(GRID_WIDTH, GRID_HEIGHT)

# Create planner
planner = AStar(environment)

# Create UAVs
uavs = [
    UAV("UAV-1", (2, 3), 90),
    UAV("UAV-2", (15, 3), 75),
    UAV("UAV-3", (10, 20), 40)
]

# Create coordinator
coordinator = AgenticCoordinator(uavs, planner)

# Sample mission event
event = {
    "event": "Investigate detected pedestrian",
    "target": (20, 15),
    "priority": 3,
    "object": "pedestrian",
    "confidence": 0.87
}

# Prepare mission context
context = coordinator.prepare_mission_context(event)

print("\n--- PREPARED MISSION CONTEXT ---")
print(context)

decision = coordinator.select_best_uav(context)

print("\n--- RULE-BASED DECISION ---")
print(decision)