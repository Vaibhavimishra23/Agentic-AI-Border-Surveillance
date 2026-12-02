
class UAV:

    def __init__(self, uav_id, start_position, battery=100):

        self.uav_id = uav_id
        self.position = start_position
        self.home_position = start_position
        self.battery = battery

        self.path = []
        self.status = "AVAILABLE"

        self.distance_travelled = 0

    def assign_path(self, path):

        self.path = path
        self.status = "ON_MISSION"

    def move_one_step(self):

        if not self.path:
            self.status = "MISSION_COMPLETED"
            return

        if self.path[0] == self.position:
            self.path.pop(0)

        if not self.path:
            self.status = "MISSION_COMPLETED"
            print(f"[{self.uav_id}] Reached target: {self.position}")
            return

        previous_position = self.position

        next_position = self.path.pop(0)

        self.position = next_position

        self.distance_travelled += 1
        self.battery -= 1

        print(
            f"[{self.uav_id}] Moving: "
            f"{previous_position} -> {self.position}"
        )

    def __str__(self):

        return (
            f"{self.uav_id} | "
            f"Position: {self.position} | "
            f"Battery: {self.battery}% | "
            f"Status: {self.status}"
        )
