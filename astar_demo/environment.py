# environment.py

import random


class Environment:

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.obstacles = set()

    def add_obstacle(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.obstacles.add((x, y))

    def add_obstacles(self, obstacles):
        for obstacle in obstacles:
            self.add_obstacle(*obstacle)

    def is_obstacle(self, position):
        return position in self.obstacles

    def is_valid_position(self, position):
        x, y = position

        return (
            0 <= x < self.width
            and
            0 <= y < self.height
            and
            position not in self.obstacles
        )

    def generate_random_obstacles(self, number, excluded=None):

        excluded = excluded or set()

        while len(self.obstacles) < number:

            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)

            position = (x, y)

            if position not in excluded:
                self.obstacles.add(position)