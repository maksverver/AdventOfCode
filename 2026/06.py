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
    assert len(adj) % (d + 1) == 0   # grid should be square

    # Assign the vertices between the two corners to the first row:
    coords = {}
    todo = []
    for v in adj:
        c = dist_to_corner[a][v]
        e = dist_to_corner[b][v]
        if c + e == d:
            coords[v] = (1, c)
            for w in adj[v]:
                todo.append((w, (2, c)))

    # Assign remaining vertices row by row
    for v, (r, c) in todo:
        if v not in coords:
            coords[v] = r, c
            for w in adj[v]:
                todo.append((w, (r + 1, c)))
    return coords

def Add(p, q):
    r1, c1 = p
    r2, c2 = q
    return (r1 + r2, c1 + c2)

def Sub(p, q):
    r1, c1 = p
    r2, c2 = q
    return (r1 - r2, c1 - c2)

def CalcTransformedCoords(targets):
    res = None
    base_coords = CalcGridCoords().items()

    # This can probably be solved exactly with a matrix inversion but I'll just
    # try all eight ways of flipping the grid instead.
    for coords in [
        {v: (+r, +c) for v, (r, c) in base_coords},
        {v: (+r, -c) for v, (r, c) in base_coords},
        {v: (-r, +c) for v, (r, c) in base_coords},
        {v: (-r, -c) for v, (r, c) in base_coords},
        {v: (+c, +r) for v, (r, c) in base_coords},
        {v: (+c, -r) for v, (r, c) in base_coords},
        {v: (-c, +r) for v, (r, c) in base_coords},
        {v: (-c, -r) for v, (r, c) in base_coords},
    ]:
        if all(Sub(targets[v], targets[w]) == Sub(coords[v], coords[w])
               for v in targets for w in targets if v < w):
            v = next(iter(targets))
            translate = Sub(targets[v], coords[v])
            assert res is None  # verify solution is unique
            res = {v: Add(p, translate) for v, p in coords.items()}
    assert res is not None
    return res

if len(adj) == 9:
    # sample
    coords = CalcTransformedCoords({
        1: (11, 20),
        2: (10, 22),
        3: (12, 20),
    })
    print(*coords[7], sep=',')
else:
    # official input
    coords = CalcTransformedCoords({
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    })
    print(*coords[2026], sep=',')
