import sys
points = {(r, c) for r, line in enumerate(sys.stdin) for c, ch in enumerate(line.strip()) if ch == '#'}
found = [c == a for a, b in points for c, d in points if c >= a and d > b and (a + d - b, b - c + a) in points and (c + d - b, d - c + a) in points]
print(sum(found))
print(len(found))
