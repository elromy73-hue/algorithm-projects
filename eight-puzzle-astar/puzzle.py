import heapq
import itertools

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def misplaced(state):
    return sum(1 for i, tile in enumerate(state) if tile != 0 and tile != GOAL[i])


def manhattan(state):
    total = 0
    for i, tile in enumerate(state):
        if tile == 0:
            continue
        goal_i = tile - 1
        total += abs(i // 3 - goal_i // 3) + abs(i % 3 - goal_i % 3)
    return total


def is_solvable(state):
    tiles = [t for t in state if t != 0]
    inversions = sum(1 for i in range(len(tiles)) for j in range(i + 1, len(tiles)) if tiles[i] > tiles[j])
    return inversions % 2 == 0


def neighbors(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            target = r * 3 + c
            new = list(state)
            new[blank], new[target] = new[target], new[blank]
            yield tuple(new)


def search(start, heuristic, use_cost=True):
    counter = itertools.count()
    frontier = [(heuristic(start), next(counter), 0, start)]
    parent = {start: None}
    best_cost = {start: 0}
    expanded = 0

    while frontier:
        _, _, cost, state = heapq.heappop(frontier)
        if cost > best_cost[state]:
            continue
        expanded += 1
        if state == GOAL:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            path.reverse()
            return path, expanded
        for nxt in neighbors(state):
            new_cost = cost + 1
            if nxt not in best_cost or (use_cost and new_cost < best_cost[nxt]):
                best_cost[nxt] = new_cost
                parent[nxt] = state
                priority = new_cost + heuristic(nxt) if use_cost else heuristic(nxt)
                heapq.heappush(frontier, (priority, next(counter), new_cost, nxt))
    return None, expanded


def astar(start, heuristic):
    return search(start, heuristic, use_cost=True)


def greedy(start, heuristic):
    return search(start, heuristic, use_cost=False)
