import sys
points = {(r, c) for r, line in enumerate(sys.stdin) for c, ch in enumerate(line.strip()) if ch == '#'}
print(sum(a == c and b < d and (a + d - b, b - c + a) in points and (c + d - b, d - c + a) in points for a, b in points for c, d in points))
print(sum(a <= c and b < d and (a + d - b, b - c + a) in points and (c + d - b, d - c + a) in points for a, b in points for c, d in points))
