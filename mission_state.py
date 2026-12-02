
class MissionState:
    def __init__(self, uavs):
        self.uavs = uavs
        self.current_event = None
        self.event_history = []

    def show_state(self):
        print("\n--- CURRENT MISSION STATE ---")

        for uav in self.uavs:
            print(
                f"{uav.uav_id} | "
                f"Position: {uav.position} | "
                f"Battery: {uav.battery}% | "
                f"Status: {uav.status} | "
                f"Task: {uav.current_task}"
            )

        print(f"Current event: {self.current_event}")
        print(f"Event history: {self.event_history}")

    def update_event(self, event, priority=1):
        self.current_event = event

        self.event_history.append({
            "event": event,
            "priority": priority
        })


