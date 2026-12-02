
from config import GRID_WIDTH, GRID_HEIGHT
from environment import Environment
from astar import AStar
from uav import UAV
from agentic_coordinator import AgenticCoordinator
from mission_state import MissionState
from mission_graph import create_mission_graph


# 1. Create environment
environment = Environment(GRID_WIDTH, GRID_HEIGHT)

planner = AStar(environment)


# 2. Create UAVs
uavs = [
    UAV("UAV-1", (2, 3), 90),
    UAV("UAV-2", (15, 3), 75),
    UAV("UAV-3", (10, 20), 40)
]


# 3. Simulate movement failure for each UAV individually
def create_failure_simulator(uav):

    def simulate_movement_failure():

        print("\n[TEST] Simulating movement failure for", uav.uav_id)

        uav.status = "MISSION_FAILED"

    return simulate_movement_failure


for uav in uavs:
    uav.move_one_step = create_failure_simulator(uav)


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


# 7. Create mission event
test_event = {
    "event": "Investigate detected pedestrian",
    "target": (20, 15),
    "priority": 3,
    "object": "pedestrian",
    "confidence": 0.87
}


# 8. Run mission
print("\n========== MISSION FAILURE TEST ==========")

result = mission_graph.invoke({
    "event_data": test_event
})


# 9. Display results
print("\n========== TEST RESULT ==========")

print("Mission status:", result.get("mission_status"))
print("Graph status:", result.get("status"))
print("Selected UAV:", result.get("selected_uav"))

mission_state.show_state()


# 10. Verify result
if (
    result.get("mission_status") == "FAILED"
    and mission_state.current_event["status"] == "FAILED"
):
    print("\nTEST PASSED: Mission failure correctly detected and recorded.")
else:
    print("\nTEST FAILED: Mission failure was not handled correctly.")