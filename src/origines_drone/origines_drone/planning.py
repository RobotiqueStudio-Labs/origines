"""Small deterministic planner used by the Terre-Air demonstrator.

It is intentionally independent of Nav2: it makes the cooperation contract
testable before it is connected to the rover's already validated stack.
"""
import heapq
import math


def plan_route(start, goal, blocked, resolution=0.1, clearance=0.28):
    """Return an obstacle-free 2-D A* route, or an empty list when impossible."""
    def grid(p):
        return (round(p[0] / resolution), round(p[1] / resolution))

    def point(cell):
        return (cell[0] * resolution, cell[1] * resolution)

    start_cell, goal_cell = grid(start), grid(goal)
    # Arena bounds retain 15 cm from the walls.
    min_cell, max_cell = round(-1.85 / resolution), round(1.85 / resolution)

    def free(cell):
        if not (min_cell <= cell[0] <= max_cell and min_cell <= cell[1] <= max_cell):
            return False
        x, y = point(cell)
        return all(math.hypot(x - ox, y - oy) > radius + clearance
                   for ox, oy, radius in blocked)

    if not free(start_cell) or not free(goal_cell):
        return []
    queue = [(0.0, 0.0, start_cell)]
    came_from, cost = {start_cell: None}, {start_cell: 0.0}
    moves = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1))
    while queue:
        _, current_cost, current = heapq.heappop(queue)
        if current == goal_cell:
            route = []
            while current is not None:
                route.append(point(current))
                current = came_from[current]
            return list(reversed(route))
        if current_cost != cost[current]:
            continue
        for dx, dy in moves:
            nxt = (current[0] + dx, current[1] + dy)
            if not free(nxt):
                continue
            step = math.hypot(dx, dy)
            candidate = current_cost + step
            if candidate < cost.get(nxt, float('inf')):
                cost[nxt] = candidate
                came_from[nxt] = current
                priority = candidate + math.dist(nxt, goal_cell)
                heapq.heappush(queue, (priority, candidate, nxt))
    return []


def route_length(route):
    return sum(math.dist(a, b) for a, b in zip(route, route[1:]))
