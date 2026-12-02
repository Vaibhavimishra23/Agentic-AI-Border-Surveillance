
class Coordinator:
    def __init__(self, mission_state, environment):
      self.mission_state = mission_state
      self.uavs = mission_state.uavs
      self.environment = environment

    def assign_event(self, event, event_position,priority=1):
        print(f"\nNew event: {event}")
        print(f"Event location: {event_position}")

        self.mission_state.update_event(event,priority)

        best_uav = None
        best_score = -1

        for uav in self.uavs:
            if uav.status != "Available":
                continue

            if uav.battery <= 30:
                continue

            distance = self.environment.shortest_distance(
               uav.position, event_position
             )
            score = uav.battery - (distance * 10) + (priority * 20)

            print(
                f"{uav.uav_id}: "
                f"Battery={uav.battery}, "
                f"Distance={distance}, "
                f"Score={score}"
            )

            if score > best_score:
                best_score = score
                best_uav = uav

        if best_uav is not None:
            print(f"\nCoordinator selected {best_uav.uav_id}")
            best_uav.assign_task(event)
        else:
            print("\nNo suitable UAV available.")

        self.mission_state.show_state()
