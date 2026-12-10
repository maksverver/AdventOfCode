from math import prod, inf
from heapq import heappush, heappop
import sys

def Neighbors(p):
    r, c = p
    return ((r - 1, c), (r, c - 1), (r + 1, c), (r, c + 1))

answer1 = 1
answer2 = 1

for part in sys.stdin.read().strip().split('\n\n'):

    grid = {(r, c): ch
        for r, line in enumerate(part.split('\n'))
        for c, ch in enumerate(line.strip())}

    def CalcShelterDist():
        todo = [p for p, ch in grid.items() if ch == 'S']
        dist = {p: 0 for p in todo}
        for p in todo:
            for q in Neighbors(p):
                if grid[q] != '#' and q not in dist:
                    dist[q] = dist[p] + 1
                    todo.append(q)
        return dist

    shelter_dist = CalcShelterDist()

    # Part 1: sum of the distance from each robot to its nearest shelter
    answer1 *= sum(shelter_dist[p] for p, ch in grid.items() if ch == '@')

    # Part 2: minimal number of steps needed to move all robots to shelters
    # if all robots try to move in the same direction at each step.
    #
    # We could use a breadth-first search like above, with a state that is a
    # tuple of all robot positions. This turns out to be too slow, so optimize
    # it with A* where the heuristic function is the maximum distance from any
    # robot to its nearest shelter.

    def Successors(pos):
        return tuple(zip(*[
             [p if grid[q] == '#' else q for q in Neighbors(p)]
             for p in pos]))

    def EstDist(pos):
        return max(shelter_dist[p] for p in pos)

    def Search():
        start = tuple(p for p, ch in grid.items() if ch == '@')
        start_est = EstDist(start)
        best_metric = {start: start_est}
        todo = [(start_est, 0, start)]
        while todo:
            p_metric, p_dist, p = heappop(todo)
            if p_metric > best_metric[p]:
                continue
            if p_metric == p_dist:
                assert all(grid[q] == 'S' for q in p)
                return p_dist
            for q in Successors(p):
                q_dist   = p_dist + 1
                q_est    = EstDist(q)
                q_metric = q_dist + q_est
                if q_metric < best_metric.get(q, inf):
                    best_metric[q] = q_metric
                    heappush(todo, (q_metric, q_dist, q))
        assert False  # no solution found!

    answer2 *= Search()

print(answer1)
print(answer2)
