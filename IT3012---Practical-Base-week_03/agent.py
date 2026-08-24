# agent.py
import random
import heapq
import math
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

    def __init__(self):
        self.plan = []
        self.active_algo = "UCS"

    def manhattan_distance(self, pos, goal):
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])

    def euclidean_distance(self, pos, goal):
        return math.sqrt(
            (pos[0] - goal[0]) ** 2 +
            (pos[1] - goal[1]) ** 2
        )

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

        reached = {start_pos}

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
                    and new_pos not in reached
                ):

                    reached.add(new_pos)

                    queue.append(
                        (
                            new_pos,
                            path + [action]
                        )
                    )

        return []

    def dfs_search(self, start_pos, goal_pos, walls, grid_size):

        width, height = grid_size
        walls = set(walls)

        directions = [
            ("Up", (0, 1)),
            ("Down", (0, -1)),
            ("Left", (-1, 0)),
            ("Right", (1, 0))
        ]

        stack = []
        stack.append((start_pos, []))

        reached = {start_pos}

        while stack:

            current, path = stack.pop()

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
                    and new_pos not in reached
                ):

                    reached.add(new_pos)

                    stack.append(
                        (
                            new_pos,
                            path + [action]
                        )
                    )

        return []

    def ucs_search(self, start_pos, goal_pos, walls, grid_size):

        import heapq

        width, height = grid_size
        walls = set(walls)

        directions = [
            ("Up", (0, 1)),
            ("Down", (0, -1)),
            ("Left", (-1, 0)),
            ("Right", (1, 0))
        ]

        priority_queue = []

        heapq.heappush(
            priority_queue,
            (0, start_pos, [])
        )

        reached = set()

        while priority_queue:

            cost, current, path = heapq.heappop(priority_queue)

            if current in reached:
                continue

            reached.add(current)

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
                    and new_pos not in reached
                ):

                    new_cost = cost + 1

                    heapq.heappush(
                        priority_queue,
                        (
                            new_cost,
                            new_pos,
                            path + [action]
                        )
                    )

        return []

    def find_path(self, start_pos, goal_pos, walls, grid_size):

        if self.active_algo == "BFS":

            return self.bfs_search(
                start_pos,
                goal_pos,
                walls,
                grid_size
            )

        elif self.active_algo == "DFS":

            return self.dfs_search(
                start_pos,
                goal_pos,
                walls,
                grid_size
            )

        elif self.active_algo == "UCS":

            return self.ucs_search(
                start_pos,
                goal_pos,
                walls,
                grid_size
            )

        return []

    def sense_and_act(self, percept):

        if percept["food_here"]:
            return "Eat"

        if not self.plan:

            start_pos = percept["position"]

            all_food = percept["all_food"]

            walls = percept["walls"]

            grid_size = percept["grid_size"]

            if not all_food:
                return "Stay"

            closest_food = min(
                all_food,
                key=lambda food: (
                    abs(food[0] - start_pos[0])
                    + abs(food[1] - start_pos[1])
                )
            )

            self.plan = self.find_path(
                start_pos,
                closest_food,
                walls,
                grid_size
            )

        if self.plan:

            return self.plan.pop(0)

        return "Stay"

agent = SearchAgent()

print(agent.manhattan_distance((0, 0), (3, 4)))
print(agent.euclidean_distance((0, 0), (3, 4)))