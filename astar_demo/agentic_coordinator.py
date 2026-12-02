
from gemini_agent import GeminiAgent


class AgenticCoordinator:

    def __init__(self, uavs, planner):

        self.uavs = uavs
        self.planner = planner
        self.gemini = GeminiAgent()
        self.safety_reserve = 10

    # Prepare mission information
    def prepare_mission_context(self, event_data):

        event = {
            "event": event_data["event"],
            "target": event_data["target"],
            "priority": event_data["priority"],
            "object": event_data.get("object"),
            "confidence": event_data.get("confidence")
        }

        # Validate the mission target
        target = event["target"]

        print("\n--- TARGET VALIDATION ---")
        print("Target:", target)
        print(
            "Target is valid:",
            self.planner.environment.is_valid_position(target)
        )
        print(
            "Target is an obstacle:",
            self.planner.environment.is_obstacle(target)
        )

        uav_information = []

        for uav in self.uavs:

            path, visited = self.planner.find_path(
                uav.position,
                event["target"]
            )

            if path is None:
                distance = None
            else:
                distance = len(path) - 1

            return_path, visited = self.planner.find_path(
                event["target"],
                uav.home_position
            )

            if return_path is None:
                return_distance = None
            else:
                return_distance = len(return_path) - 1

            uav_data = {
                "uav_id": uav.uav_id,
                "position": uav.position,
                "home_position": uav.home_position,
                "battery": uav.battery,
                "status": uav.status,
                "distance": distance,
                "return_distance": return_distance
            }

            uav_information.append(uav_data)

        context = {
            "mission_event": event,
            "uavs": uav_information
        }

        return context

    # Check whether UAV has enough battery
    def is_uav_feasible(self, uav_data):

        distance = uav_data["distance"]
        return_distance = uav_data["return_distance"]

        print("\n--- FEASIBILITY DEBUG ---")
        print("UAV:", uav_data["uav_id"])
        print("Status:", uav_data["status"])
        print("Battery:", uav_data["battery"])
        print("Outbound distance:", distance)
        print("Return distance:", return_distance)

        if uav_data["status"] != "AVAILABLE":
            print("REJECTED: UAV is not available.")
            return False

        if distance is None or return_distance is None:
            print("REJECTED: One or both paths do not exist.")
            return False

        required_battery = (
            distance
            + return_distance
            + self.safety_reserve
        )

        print("Required battery:", required_battery)

        if uav_data["battery"] < required_battery:
            print("REJECTED: Insufficient battery.")
            return False

        print("RESULT: UAV IS FEASIBLE.")
        return True

    # Select UAV using Gemini and Python validation
    def select_best_uav(self, context):

        print("\n--- GEMINI REASONING ---")

        try:

            gemini_result = self.gemini.analyze_mission(context)

            print("Gemini explanation:")
            print(gemini_result["reasoning"])

            selected_uav_id = gemini_result["selected_uav"]

            print("\nGemini recommended:", selected_uav_id)

            for uav_data in context["uavs"]:

                if uav_data["uav_id"] == selected_uav_id:

                    if self.is_uav_feasible(uav_data):

                        priority = context["mission_event"]["priority"]

                        score = (
                            uav_data["battery"]
                            - uav_data["distance"]
                            + (priority * 20)
                        )

                        print("Coordinator validation: PASSED")

                        return {
                            "selected_uav": selected_uav_id,
                            "score": score,
                            "reasoning": gemini_result["reasoning"]
                        }

                    else:
                        print("Coordinator validation: FAILED")

                    break

            else:
                print("Gemini selected an unknown UAV.")

        except Exception as error:

            print("Gemini reasoning failed:", error)

        # Python-based fallback
        print("\n--- PYTHON-BASED FALLBACK ---")

        priority = context["mission_event"]["priority"]

        best_uav = None
        best_score = float("-inf")

        for uav_data in context["uavs"]:

            if not self.is_uav_feasible(uav_data):
                continue

            score = (
                uav_data["battery"]
                - uav_data["distance"]
                + (priority * 20)
            )

            print(uav_data["uav_id"], "Score:", score)

            if score > best_score:
                best_score = score
                best_uav = uav_data

        if best_uav is None:

            print("No suitable UAV available.")
            return None

        return {
            "selected_uav": best_uav["uav_id"],
            "score": best_score,
            "reasoning": "Selected using Python fallback algorithm."
        }
