class UAV:
    def __init__(self, uav_id, position, battery):
        self.uav_id = uav_id
        self.position = position
        self.battery = battery
        self.status = "Available"
        self.current_task = None

    def assign_task(self, task):
        self.current_task = task
        self.status = "Assigned"
        print(f"{self.uav_id} assigned to {task}")

    def complete_task(self):
        if self.current_task is None:
            print(f"{self.uav_id} has no task to complete.")
            return

        print(f"{self.uav_id} completed: {self.current_task}")

        self.current_task = None
        self.status = "Available"

    def update_after_mission(self, new_position, battery_used):
      self.position = new_position
      self.battery = max(0, self.battery - battery_used)

      print(f"{self.uav_id} returned to {new_position}")
      print(f"Remaining battery: {self.battery}%")

        