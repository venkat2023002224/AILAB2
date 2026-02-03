import random
from collections import deque

# Environment settings
ROWS, COLS = 5, 5
DIRT_PROBABILITY = 0.3
OBSTACLE_PROBABILITY = 0.15

class Environment:
    def __init__(self):
        self.grid = self.create_grid()

    def create_grid(self):
        grid = []
        for r in range(ROWS):
            row = []
            for c in range(COLS):
                if random.random() < OBSTACLE_PROBABILITY:
                    row.append("X")  # obstacle
                elif random.random() < DIRT_PROBABILITY:
                    row.append("D")  # dirty
                else:
                    row.append("C")  # clean
            grid.append(row)
        return grid

    def display(self, agent_pos):
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) == agent_pos:
                    print("V", end=" ")
                else:
                    print(self.grid[r][c], end=" ")
            print()
        print()

class VacuumAgent:
    def __init__(self, env):
        self.env = env
        self.position = (0, 0)
        self.battery = 100
        self.cleaned = 0

    def is_dirty(self, pos):
        r, c = pos
        return self.env.grid[r][c] == "D"

    def clean(self):
        r, c = self.position
        if self.env.grid[r][c] == "D":
            self.env.grid[r][c] = "C"
            self.cleaned += 1
            self.

