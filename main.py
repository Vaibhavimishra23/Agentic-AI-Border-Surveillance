from uav import UAV
from coordinator import Coordinator
from environment import Environment
from mission_state import MissionState
print("MAIN.PY UPDATED VERSION RUNNING")

uav1 = UAV("UAV-1", "A", 90)
uav2 = UAV("UAV-2", "F", 60)
uav3 = UAV("UAV-3", "H", 25)

uavs = [uav1, uav2, uav3]

environment = Environment()
environment.show_environment()
print("\nTesting shortest distances:")
print("A to E:", environment.shortest_distance("A", "E"))
print("F to E:", environment.shortest_distance("F", "E"))
print("H to E:", environment.shortest_distance("H", "E"))

mission_state = MissionState(uavs)

coordinator = Coordinator(mission_state,environment)


coordinator.assign_event("Investigate Sector E", "E")

uav1.update_after_mission("E", 15)
uav1.complete_task()

coordinator.assign_event("Investigate Sector D", "D", priority=3)
coordinator.assign_event("Investigate Sector B", "B")

mission_state.show_state()

print("\n--- TEST: NO SUITABLE UAV ---")
coordinator.assign_event("Test Event", "E")

print("\n--- TEST: BATTERY ELIGIBILITY ---")

uav3.battery = 50

coordinator.assign_event(
    "Battery Test Event",
    "E",
    priority=1
)

print("\n--- TEST: PRIORITY SCORING ---")

uav3.complete_task()

coordinator.assign_event(
    "High Priority Test",
    "E",
    priority=3
)

print("\n--- TEST: BUSY UAV REJECTION ---")

coordinator.assign_event(
    "Busy UAV Test",
    "F",
    priority=1
)