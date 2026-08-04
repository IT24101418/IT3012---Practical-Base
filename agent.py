# agent.py
import random
from collections import deque

class GreedyGridAgent:
    """Original Agent"""

    def __init__(self):
        self.actions_pool = ["Up", "Down", "Left", "Right"]

    def sense_and_act(self, percept):
        return random.choice(self.actions_pool)


class SimpleReflexAgent:
    """
    Simple Reflex Agent
    Uses only Condition-Action rules.
    """

    def sense_and_act(self, percept):

        if percept["food_here"]:
            return "Eat"

        elif percept["wall_ahead"]:
            return "Left"

        else:
            return "Right"


class ModelBasedAgent:

    def __init__(self):
        self.last_failed = False

    def sense_and_act(self, percept):

        if percept["food_here"]:
            self.last_failed = False
            return "Eat"

        if percept["wall_ahead"]:

            if self.last_failed:
                self.last_failed = False
                return "Right"

            else:
                self.last_failed = True
                return "Left"

        self.last_failed = False
        return "Right"

class SearchAgent:

    def bfs_search(self, start_pos, goal_pos, walls, grid_size):

        width, height = grid_size
        walls = set(walls)

        directions = [
            ("Up", (0, 1)),
            ("Down", (0, -1)),
            ("Left", (-1, 0)),
            ("Right", (1, 0))
        ]

        queue = deque()
        queue.append((start_pos, []))

        visited = {start_pos}

        while queue:

            current, path = queue.popleft()

            if current == goal_pos:
                return path

            for action, (dx, dy) in directions:

                nx = current[0] + dx
                ny = current[1] + dy

                new_pos = (nx, ny)

                if (
                    0 <= nx < width
                    and 0 <= ny < height
                    and new_pos not in walls
                    and new_pos not in visited
                ):

                    visited.add(new_pos)

                    queue.append(
                        (
                            new_pos,
                            path + [action]
                        )
                    )

        return []