from collections import defaultdict
import sys

# Parse input into adjaceny lists
# adj[v] is a list of all neighbors w of v
adj = defaultdict(list)
for line in sys.stdin:
    v, t = line.strip().split('-')
    v = int(v)
    for w in map(int, t.split(',')):
        adj[v].append(w)
        adj[w].append(v)

# Identify corners (vertices with degree 2)
corners = [v for v in adj if len(adj[v]) == 2]
assert len(corners) == 4

# Calculate distance from each corner to the other nodes in the grid
def Bfs(start):
    todo = [start]
    dist = {start: 0}
    for v in todo:
        for w in adj[v]:
            if w not in dist:
                dist[w] = dist[v] + 1
                todo.append(w)
    return dist

dist_to_corner = {v: Bfs(v) for v in corners}

# Part 1: identify the center of the grid, which is the vertex where the
# distance to the nearest corner is greatest.
center = max(adj, key=lambda v: min(dist[v] for dist in dist_to_corner.values()))
print(center)

def CalcGridCoords():
    # Pick two adjacent two corners to form the top row of the grid:
    a = corners[0]
    b = min((v for v in corners if v != a), key=lambda v: dist_to_corner[a][v])

    d = dist_to_corner[a][b]
    assert len(adj) % (d + 1) == 0   # grid should be rectangular

    # Assign the vertices between the two corners to the first row:
    coords = {}
    todo = []
    for v in adj:
        c = dist_to_corner[a][v]
        e = dist_to_corner[b][v]
        if c + e == d:
            coords[v] = (1, c)
            todo.append(v)

    # Assign remaining vertices row by row
    for v in todo:
        for w in adj[v]:
            if w not in coords:
                r, c = coords[v]
                coords[w] = r + 1, c
                todo.append(w)
    return coords

def Add(p, q):
    r1, c1 = p
    r2, c2 = q
    return (r1 + r2, c1 + c2)

def Sub(p, q):
    r1, c1 = p
    r2, c2 = q
    return (r1 - r2, c1 - c2)

def CalcTransform():
    # This can probably be solved exactly with a matrix inversion but I'll just
    # try all eight ways of flipping the grid instead.
    transform, = (t for t in [
            lambda p: (+p[0], +p[1]),
            lambda p: (+p[0], -p[1]),
            lambda p: (-p[0], +p[1]),
            lambda p: (-p[0], -p[1]),
            lambda p: (+p[1], +p[0]),
            lambda p: (+p[1], -p[0]),
            lambda p: (-p[1], +p[0]),
            lambda p: (-p[1], -p[0]),
        ] if all(
                Sub(targets[v], targets[w]) == Sub(t(coords[v]), t(coords[w]))
                for v in targets for w in targets if v < w))

    v = next(iter(targets))
    translation = Sub(targets[v], transform(coords[v]))
    return lambda p: Add(transform(p), translation)

coords = CalcGridCoords()

if len(adj) == 9:
    # sample
    targets = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20),
    }
    answer2_id = 7
else:
    # official input
    targets = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }
    answer2_id = 2026

transform = CalcTransform()
print(*transform(coords[answer2_id]), sep=',')
