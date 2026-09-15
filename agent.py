# agent.py
import random
import heapq
import math
from collections import deque
from logic_engine import KnowledgeBase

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
        self.active_algo = "AStar"

        self.kb = KnowledgeBase()

        self.kb.tell_rule(
            ['TargetVisible', 'HasDust'],
            'SafeToEngage'
        )

        self.kb.tell_rule(
            ['SafeToEngage', 'BloodseekerMissing'],
            'Retreat'
        )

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

    def astar_search(
        self,
        start_pos,
        goal_pos,
        walls,
        grid_size,
        toxic_traps,
        opponents,
        heuristic_type='manhattan'
    ):

        width, height = grid_size
        walls = set(walls)

        toxic_traps = set(toxic_traps)
        opponents = set(opponents)

        directions = [
            ("Up", (0, 1)),
            ("Down", (0, -1)),
            ("Left", (-1, 0)),
            ("Right", (1, 0))
        ]

        priority_queue = []

        if heuristic_type == "euclidean":
            h = self.euclidean_distance(start_pos, goal_pos)
        else:
            h = self.manhattan_distance(start_pos, goal_pos)

        heapq.heappush(
            priority_queue,
            (h, 0, start_pos, [])
        )

        reached_states = set()

        while priority_queue:

            f_cost, g_cost, current_pos, path_taken = heapq.heappop(
                priority_queue
            )

            if current_pos == goal_pos:
                return path_taken

            if current_pos in reached_states:
                continue

            reached_states.add(current_pos)

            for action, (dx, dy) in directions:

                nx = current_pos[0] + dx
                ny = current_pos[1] + dy

                new_pos = (nx, ny)

                if (
                    0 <= nx < width
                    and 0 <= ny < height
                    and new_pos not in walls
                    and new_pos not in reached_states
                ):

                    # Clear previous facts
                    self.kb.clear_facts()
                    
                    # Check the percepts for this tile
                    if new_pos == goal_pos:
                        self.kb.tell_fact("TargetVisible")

                     # HasDust
                    if new_pos in toxic_traps:
                        self.kb.tell_fact("HasDust")

                    # BloodseekerMissing
                    if new_pos in opponents:
                        self.kb.tell_fact("BloodseekerMissing")    
                    
                    # Run Forward Chaining
                    self.kb.forward_chain()
                    
                    # If Retreat is deduced, this tile is infeasible
                    if "Retreat" in self.kb.facts:
                        continue
                    
                    new_g = g_cost + 1

                    
                    if heuristic_type == "euclidean":
                        new_h = self.euclidean_distance(
                            new_pos,
                            goal_pos
                        )
                    else:
                        new_h = self.manhattan_distance(
                            new_pos,
                            goal_pos
                        )

                    new_f = new_g + new_h

                    heapq.heappush(
                        priority_queue,
                        (
                            new_f,
                            new_g,
                            new_pos,
                            path_taken + [action]
                        )
                    )

        return []

    def find_path(
        self,
        start_pos,
        goal_pos,
        walls,
        grid_size,
        toxic_traps,
        opponents
    ):

        if self.active_algo == "BFS":

            return self.bfs_search(
                start_pos,
                goal_pos,
                walls,
                grid_size
            )

        elif self.active_algo == "AStar":

            return self.astar_search(
                start_pos,
                goal_pos,
                walls,
                grid_size,
                toxic_traps,
                opponents
            )

        elif self.active_algo == "UCS":

            return self.ucs_search(
                start_pos,
                goal_pos,
                walls,
                grid_size
            )

        elif self.active_algo == "AStar":

            return self.astar_search(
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

            toxic_traps = percept["toxic_traps"]
            
            opponents = percept["opponents"]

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
                grid_size,
                toxic_traps,
                opponents
            )

        if self.plan:

            return self.plan.pop(0)

        return "Stay"