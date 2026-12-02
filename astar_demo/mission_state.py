
class MissionState:

    def __init__(self, uavs):

        self.uavs = uavs
        self.current_event = None
        self.event_history = []

    # Record a new mission event
    def update_event(
        self,
        event,
        target,
        priority,
        original_target=None
    ):

        if original_target is None:
            original_target = target

        self.current_event = {
            "event": event,
            "original_target": original_target,
            "adjusted_target": target,
            "target": target,
            "priority": priority,
            "status": "IN_PROGRESS"
        }

        self.event_history.append(
            self.current_event.copy()
        )

    # Update mission result
    def update_mission_result(self, status):

        if self.current_event is not None:

            self.current_event["status"] = status

            if self.event_history:

                self.event_history[-1]["status"] = status

    # Display current system state
    def show_state(self):

        print("\n--- CURRENT MISSION STATE ---")

        for uav in self.uavs:

            print(
                f"{uav.uav_id} | "
                f"Position: {uav.position} | "
                f"Battery: {uav.battery}% | "
                f"Status: {uav.status}"
            )

        print("\nCurrent event:", self.current_event)

        print("\nEvent history:")

        for event in self.event_history:
            print(event)
