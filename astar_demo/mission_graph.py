
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Shared state passed between graph nodes
class MissionGraphState(TypedDict, total=False):

    event_data: dict
    context: dict
    decision: dict
    selected_uav: str
    path: list
    visited_nodes: list
    status: str
    mission_status: str
    steps_taken: int
    error: str


# 2. Create the mission workflow
def create_mission_graph(coordinator, planner, mission_state, environment):

    # Find the nearest valid and reachable target
    def find_nearest_reachable_target(original_target):

        target_x, target_y = original_target

        candidates = []

        for x in range(environment.width):
            for y in range(environment.height):

                candidate = (x, y)

                if not environment.is_valid_position(candidate):
                    continue

                distance = (
                    abs(x - target_x)
                    + abs(y - target_y)
                )

                candidates.append((distance, candidate))

        # Check nearest candidates first
        candidates.sort(key=lambda item: item[0])

        for distance, candidate in candidates:

            for uav in coordinator.uavs:

                if uav.status != "AVAILABLE":
                    continue

                path, visited = planner.find_path(
                    uav.position,
                    candidate
                )

                if path is None:
                    continue

                return_path, visited = planner.find_path(
                    candidate,
                    uav.home_position
                )

                if return_path is None:
                    continue

                required_battery = (
                    (len(path) - 1)
                    + (len(return_path) - 1)
                    + coordinator.safety_reserve
                )

                if uav.battery >= required_battery:

                    return candidate

        return None

    # Node 1: Prepare mission information
    def prepare_context(state: MissionGraphState):

        print("\n[GRAPH] Preparing mission context...")

        event = dict(state["event_data"])

        original_target = event["target"]

        print("\n[GRAPH] Original YOLO target:", original_target)

        # Check whether the original target is valid
        if environment.is_valid_position(original_target):

            adjusted_target = original_target

            print("[GRAPH] Original target is valid.")

        else:

            print("[GRAPH] Original target is blocked or invalid.")
            print("[GRAPH] Searching for nearest reachable target...")

            adjusted_target = find_nearest_reachable_target(
                original_target
            )

        if adjusted_target is not None:

            event["original_target"] = original_target
            event["target"] = adjusted_target

            if adjusted_target != original_target:

                print("[GRAPH] Original target:", original_target)
                print("[GRAPH] Adjusted target:", adjusted_target)

                print(
                    "[GRAPH] Manhattan adjustment distance:",
                    abs(adjusted_target[0] - original_target[0])
                    + abs(adjusted_target[1] - original_target[1])
                )

            else:

                print("[GRAPH] No target adjustment required.")

        else:

            print("[GRAPH] No reachable valid target found.")

            event["original_target"] = original_target
            event["target"] = original_target

        # Update mission state using the simulation target
        mission_state.update_event(
            event["event"],
            event["target"],
            event["priority"],
            original_target=event["original_target"]
        )

        context = coordinator.prepare_mission_context(event)

        return {
            "context": context,
            "event_data": event
        }

    # Node 2: Select a suitable UAV
    def select_uav(state: MissionGraphState):

        print("[GRAPH] Selecting suitable UAV...")

        decision = coordinator.select_best_uav(
            state["context"]
        )

        return {"decision": decision}

    # Node 3: Check UAV selection
    def check_decision(state: MissionGraphState):

        decision = state.get("decision")

        if decision and decision.get("selected_uav"):
            return "plan_route"

        return "no_uav"

    # Node 4: Plan route using A*
    def plan_route(state: MissionGraphState):

        print("[GRAPH] Planning route using A*...")

        uav_id = state["decision"]["selected_uav"]

        selected_uav = None

        for uav in coordinator.uavs:

            if uav.uav_id == uav_id:
                selected_uav = uav
                break

        if selected_uav is None:

            return {
                "status": "FAILED",
                "error": "Selected UAV could not be found."
            }

        target = state["event_data"]["target"]

        path, visited = planner.find_path(
            selected_uav.position,
            target
        )

        if path is None:

            return {
                "status": "FAILED",
                "error": "No valid route found."
            }

        print("[GRAPH] Route planned successfully.")

        return {
            "selected_uav": uav_id,
            "path": path,
            "visited_nodes": visited,
            "status": "READY"
        }

    # Node 5: Check whether route planning succeeded
    def check_route(state: MissionGraphState):

        if state.get("status") == "READY":
            return "execute_mission"

        return "update_failure"

    # Node 6: Execute the mission
    def execute_mission(state: MissionGraphState):

        print("[GRAPH] Executing mission...")

        uav_id = state["selected_uav"]

        selected_uav = None

        for uav in coordinator.uavs:

            if uav.uav_id == uav_id:
                selected_uav = uav
                break

        if selected_uav is None:

            return {
                "mission_status": "FAILED",
                "steps_taken": 0
            }

        starting_distance = selected_uav.distance_travelled

        planned_path = state["path"].copy()

        selected_uav.assign_path(planned_path.copy())

        movement_count = 0
        movement_limit = 100
        obstacle_added = False

        # Demonstrate dynamic replanning during the first mission only
        first_mission = len(mission_state.event_history) == 1

        target = state["event_data"]["target"]

        while selected_uav.status == "ON_MISSION":

            if movement_count >= movement_limit:

                print("[GRAPH] Safety limit reached.")

                selected_uav.status = "MISSION_FAILED"
                break

            # Introduce a new obstacle after 3 movements
            if (
                first_mission
                and not obstacle_added
                and movement_count >= 3
                and len(selected_uav.path) > 2
            ):

                obstacle = selected_uav.path[2]

                if (
                    obstacle != selected_uav.position
                    and obstacle != target
                    and not environment.is_obstacle(obstacle)
                ):

                    environment.add_obstacle(*obstacle)

                    print("\n[GRAPH] NEW OBSTACLE DETECTED")
                    print("[GRAPH] Obstacle position:", obstacle)

                    new_path, visited = planner.find_path(
                        selected_uav.position,
                        target
                    )

                    if new_path is None or len(new_path) <= 1:

                        print("[GRAPH] No alternative route available.")

                        selected_uav.status = "MISSION_FAILED"
                        break

                    selected_uav.assign_path(new_path.copy())

                    planned_path = new_path.copy()

                    print("[GRAPH] New route:", new_path)
                    print("[GRAPH] Replanning successful!")

                    obstacle_added = True

            selected_uav.move_one_step()

            movement_count += 1

        steps_taken = (
            selected_uav.distance_travelled - starting_distance
        )

        print("[GRAPH] Mission execution finished.")

        return {
            "steps_taken": steps_taken,
            "path": planned_path
        }

    # Node 7: Verify mission completion
    def verify_mission(state: MissionGraphState):

        print("[GRAPH] Verifying mission completion...")

        uav_id = state["selected_uav"]

        target = state["event_data"]["target"]

        selected_uav = None

        for uav in coordinator.uavs:

            if uav.uav_id == uav_id:
                selected_uav = uav
                break

        if (
            selected_uav is not None
            and selected_uav.position == target
            and selected_uav.status == "MISSION_COMPLETED"
        ):

            print("[GRAPH] Mission completed successfully.")

            return {"mission_status": "COMPLETED"}

        print("[GRAPH] Mission failed.")

        return {"mission_status": "FAILED"}

    # Node 8: Update mission state after execution
    def update_mission_state(state: MissionGraphState):

        mission_status = state["mission_status"]

        mission_state.update_mission_result(mission_status)

        return {"status": mission_status}

    # Node 9: No suitable UAV available
    def no_uav(state: MissionGraphState):

        print("[GRAPH] No suitable UAV available.")

        mission_state.update_mission_result(
            "NO_UAV_AVAILABLE"
        )

        return {"status": "NO_UAV_AVAILABLE"}

    # Node 10: Update state when route planning fails
    def update_failure(state: MissionGraphState):

        print("[GRAPH] Mission could not be executed.")

        mission_state.update_mission_result("FAILED")

        return {"status": "FAILED"}

    # 3. Build the graph
    graph = StateGraph(MissionGraphState)

    graph.add_node("prepare_context", prepare_context)
    graph.add_node("select_uav", select_uav)
    graph.add_node("plan_route", plan_route)
    graph.add_node("execute_mission", execute_mission)
    graph.add_node("verify_mission", verify_mission)
    graph.add_node("update_mission_state", update_mission_state)
    graph.add_node("no_uav", no_uav)
    graph.add_node("update_failure", update_failure)

    # 4. Define graph connections
    graph.add_edge(START, "prepare_context")

    graph.add_edge("prepare_context", "select_uav")

    graph.add_conditional_edges(
        "select_uav",
        check_decision,
        {
            "plan_route": "plan_route",
            "no_uav": "no_uav"
        }
    )

    graph.add_conditional_edges(
        "plan_route",
        check_route,
        {
            "execute_mission": "execute_mission",
            "update_failure": "update_failure"
        }
    )

    graph.add_edge("execute_mission", "verify_mission")

    graph.add_edge("verify_mission", "update_mission_state")

    graph.add_edge("update_mission_state", END)

    graph.add_edge("no_uav", END)

    graph.add_edge("update_failure", END)

    # 5. Compile the graph
    return graph.compile()
