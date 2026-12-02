class Environment:
    def __init__(self):
        self.sectors = {
            "A": ["B", "D"],
            "B": ["A", "C", "E"],
            "C": ["B", "F"],
            "D": ["A", "E", "G"],
            "E": ["B", "D", "F", "H"],
            "F": ["C", "E", "I"],
            "G": ["D", "H"],
            "H": ["E", "G", "I"],
            "I": ["F", "H"]
        }

    def show_environment(self):
        print("\nBorder Environment:")
        print("A - B - C")
        print("|   |   |")
        print("D - E - F")
        print("|   |   |")
        print("G - H - I")

    
    def shortest_distance(self, start, destination):
        queue = [(start, 0)]
        visited = [start]

        while queue:
            current, distance = queue.pop(0)

            if current == destination:
                return distance

            for neighbor in self.sectors[current]:
                if neighbor not in visited:
                    visited.append(neighbor)
                    queue.append((neighbor, distance + 1))

        return -1
