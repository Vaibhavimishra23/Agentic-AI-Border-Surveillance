
from config import GRID_WIDTH, GRID_HEIGHT
from environment import Environment
from astar import AStar
from uav import UAV
from agentic_coordinator import AgenticCoordinator
from mission_state import MissionState
from mission_graph import create_mission_graph


# 1. Create environment
environment = Environment(GRID_WIDTH, GRID_HEIGHT)

obstacles = [
    (5, 2), (5, 3), (5, 4), (5, 5), (5, 6),
    (10, 6), (10, 7), (10, 8), (10, 9),
    (14, 3), (14, 4), (14, 5),
    (15, 5), (16, 5)
]

environment.add_obstacles(obstacles)


# 2. Create A* planner
planner = AStar(environment)


# 3. Create UAVs
uavs = [
    UAV("UAV-1", (2, 3), 90),
    UAV("UAV-2", (15, 3), 75),
    UAV("UAV-3", (10, 20), 40)
]


# 4. Create coordinator
coordinator = AgenticCoordinator(uavs, planner)


# 5. Create mission state
mission_state = MissionState(uavs)


# 6. Build LangGraph
mission_graph = create_mission_graph(
    coordinator,
    planner,
    mission_state,
    environment
)


# 7. Test mission event
test_event = {
    "event": "Investigate detected pedestrian",
    "target": (10, 15),
    "priority": 3,
    "object": "pedestrian",
    "confidence": 0.522
}


print("\n========== LANGGRAPH TEST ==========")


# 8. Run the graph
result = mission_graph.invoke({
    "event_data": test_event
})


# 9. Display graph result
print("\n========== GRAPH RESULT ==========")

print("Status:", result.get("status"))
print("Selected UAV:", result.get("selected_uav"))
print("Decision:", result.get("decision"))
print("Planned route:", result.get("path"))
print("Steps taken:", result.get("steps_taken"))


# 10. Display updated mission state
mission_state.show_state()
