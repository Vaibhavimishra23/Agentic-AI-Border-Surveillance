
import heapq


class AStar:

    def __init__(self, environment):
        self.environment = environment

    def heuristic(self, current, goal):
        """
        Manhattan distance heuristic.
        """

        return (
            abs(current[0] - goal[0])
            +
            abs(current[1] - goal[1])
        )

    def get_neighbors(self, node):

        x, y = node

        possible_moves = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]

        neighbors = []

        for dx, dy in possible_moves:

            neighbor = (
                x + dx,
                y + dy
            )

            if self.environment.is_valid_position(neighbor):
                neighbors.append(neighbor)

        return neighbors

    def reconstruct_path(self, came_from, current):

        path = [current]

        while current in came_from:

            current = came_from[current]
            path.append(current)

        path.reverse()

        return path

    def find_path(self, start, goal):

        # Check whether start and goal are valid
        if not self.environment.is_valid_position(start):
            return None, set()

        if not self.environment.is_valid_position(goal):
            return None, set()

        open_list = []

        heapq.heappush(
            open_list,
            (0, start)
        )

        came_from = {}

        g_score = {
            start: 0
        }

        f_score = {
            start: self.heuristic(start, goal)
        }

        visited = set()

        while open_list:

            _, current = heapq.heappop(open_list)

            if current in visited:
                continue

            visited.add(current)

            # Goal reached
            if current == goal:

                path = self.reconstruct_path(
                    came_from,
                    current
                )

                return path, visited

            for neighbor in self.get_neighbors(current):

                tentative_g = g_score[current] + 1

                if (
                    neighbor not in g_score
                    or tentative_g < g_score[neighbor]
                ):

                    came_from[neighbor] = current

                    g_score[neighbor] = tentative_g

                    f_score[neighbor] = (
                        tentative_g
                        +
                        self.heuristic(
                            neighbor,
                            goal
                        )
                    )

                    heapq.heappush(
                        open_list,
                        (
                            f_score[neighbor],
                            neighbor
                        )
                    )

        # No path found
        return None, visited
