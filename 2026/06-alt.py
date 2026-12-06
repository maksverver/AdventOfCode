from collections import defaultdict
import os
import sys
import time

TEST = os.environ.get('TEST', '0') != '0'

def dprint(*args, **kwargs):
    if not TEST:
        sys.stderr.write('[%6.3fs] ' % time.process_time())
        print(*args, **kwargs, file=sys.stderr)

dprint('Parsing input')
adj = defaultdict(list)
for line in sys.stdin:
    v, t = line.strip().split('-')
    v = int(v)
    for width in map(int, t.split(',')):
        adj[v].append(width)
        adj[width].append(v)

dprint('Identifying corners')
corners = [v for v, ws in adj.items() if len(ws) == 2]
assert len(corners) == 4

# Calculate distance from each corner to the other nodes in the grid
def Bfs(start):
    dist = {start: 0}
    todo = [start]
    for v in todo:
        for w in adj[v]:
            if w not in dist:
                dist[w] = dist[v] + 1
                todo.append(w)
    return dist

dprint('Calculating distance to corners')
da = Bfs(corners[0])                # distance to corner 'a'
corners.sort(key=da.__getitem__)
db = Bfs(corners[1])                # distance to corner 'b'
dab = da[corners[1]]                # distance from corner 'a' to corner 'b'

dprint('Calculating grid center')
width = dab + 1
height = len(adj) // width
assert width % 2 == 1 and height % 2 == 1 and width*height == len(adj)
center_rc = (height // 2, width // 2)

dprint('Calculating grid coordinates')
coords = {}
for v, x in da.items():
    y = db[v]
    rc = ((x + y - dab)//2, (x - y + dab)//2)
    if rc == center_rc:
        # Part 1: print vertex at center of grid
        print(v)
    coords[v] = rc

dprint('Calculating coordinate transformation')
if len(adj) == 9:
    # sample
    tr0, tc0 = 11, 20
    tr1, tc1 = 10, 22
    tr2, tc2 = 12, 20
    v = 7
else:
    # official input
    tr0, tc0 = 47, 30
    tr1, tc1 = 29, 59
    tr2, tc2 = 56, 35
    v = 2026

# The four existing coordinate pairs
r0, c0 = coords[1]
r1, c1 = coords[2]
r2, c2 = coords[3]
ar, ac = coords[v]

# Translate so (r0, c0) becomes the origin
r1 -= r0; c1 -= c0
r2 -= r0; c2 -= c0
ar -= r0; ac -= c0

# Same for the target coordinates
tr1 -= tr0; tc1 -= tc0
tr2 -= tr0; tc2 -= tc0

# Now I want to do a linear transform so (r1, c1) and (r2, c2) become
# (1, 0) and (0, 1) respectively, which means inverting a 2x2 matrix:
#
#      r1 r2            c2 -r2
#  M = c1 c2    M^-1 = -c1  r1  / det(M)  where det(M) = r1×c2 - r2×c1
#
det = r1*c2 - r2*c1
assert det != 0
a, b =  c2, -r2
c, d = -c1,  r1

# Then transform (r1, c1) and (r2, c2) to (tr1, tc1) and (tr2, tc2)
# by pre-multiplying with:
#
#       tr1 tr2
#       tc1 tc2
#
(a, b,
 c, d) = (
    tr1*a + tr2*c, tr1*b + tr2*d,
    tc1*a + tc2*c, tc1*b + tc2*d)

# Now multiply that matrix with the (ar, ac) to get the transformed answer
# coordinates which is the only thing we are actually interested in.
ar, ac = a*ar + b*ac, c*ar + d*ac
assert ar % det == 0 and ac % det == 0
print(ar // det + tr0, ac // det + tc0, sep=',')
dprint('End')
