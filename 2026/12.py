from collections import defaultdict
from functools import cache
from heapq import heappush, heappop
from math import inf
import sys

# Parse input
H = W = None
recursive_grids = {}
mundane_grids = {}
for part in sys.stdin.read().strip().split('\n\n\n'):
    lines = part.split('\n')
    if H is None: H = (len(lines) - 3)//2
    if W is None: W = len(lines[3])
    assert len(lines) == 2*H + 3
    _, room_name, _ = lines[0].split('"')
    assert lines[1] == ''
    recursive_grids[room_name] = lines[2:H+2]
    assert lines[H+2] == ''
    mundane_grids[room_name] = lines[H+3:2*H+3]

assert H is not None and W is not None and H % 2 == 1 and W % 2 == 1

# Calculates the points on the sides of the square of a rectangle
def GetPoints(r, c):
    return [
        (2*r + 0, 2*c + 1),  # top
        (2*r + 1, 2*c + 2),  # right
        (2*r + 2, 2*c + 1),  # bottom
        (2*r + 1, 2*c + 0),  # left
    ]

# Assume every map, both on the mundane and recursive levels, only has openings
# that lead to an exit in up to 4 spaces: the middle of each of the sides.
openings = UP, RG, DN, LF = [
    (  0,   W),  # UP
    (  H, 2*W),  # RG
    (2*H,   W),  # DN
    (  H,   0),  # LF
]

def MundaneGraph(grid):
    adj = defaultdict(list)
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            assert ch in '.#'
            if ch == '.':
                points = GetPoints(r, c)
                for v in points:
                    for w in points:
                        if v != w:
                            adj[v].append((1, w))
    return adj

@cache
def GetConnections(room, level):
    res = {}
    adj = GetRoomGraph(room, level)
    for start in openings:
        # Use Dijkstra's algorithm to find the shortest path
        # from `start` to all reachable cells.
        dist = {start: 0}
        todo = [(0, start)]
        while todo:
            v_dist, v = heappop(todo)
            if v_dist > dist[v]:
                continue
            for d, w in adj[v]:
                w_dist = v_dist + d
                if w_dist < dist.get(w, inf):
                    dist[w] = w_dist
                    heappush(todo, (w_dist, w))
        for finish in openings:
            res[start, finish] = dist.get(finish, inf)
    return res

@cache
def GetRoomGraph(room, level):
    if level == 0:
        return MundaneGraph(mundane_grids[room])

    # Calculate room graph by expanding recursively.
    adj = defaultdict(list)
    for r, row in enumerate(recursive_grids[room]):
        for c, ch in enumerate(row):
            points = GetPoints(r, c)
            conn = GetConnections(ch, level - 1)
            for i, v in zip(openings, points):
                for j, w in zip(openings, points):
                    d = conn[i, j]
                    if d < inf:
                        adj[v].append((d, w))
    return adj

print(GetConnections('T', 9)[LF,RG] - 1)
