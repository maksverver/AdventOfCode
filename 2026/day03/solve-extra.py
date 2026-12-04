#!/usr/bin/env python3
#
# Solution for day 3 that runs in time O(m^2) where m is the number of open
# spaces in the grid, as opposed to the default solution which runs in O(n^2)
# time where n is the number of trees in the grid. This solution is faster for
# input grids which are mostly filled with trees.
#
# The algorithm is based on first calculating the total number of squares in
# a square grid, and then subtracting the squares that have at least one open
# corner.
#
# To do that efficiently, I first calculate for each open square the number of
# squares within the grid that have that open square as one of its corners. This
# can be done with a closed form formula (see below).
#
# Second I count all squares with at least two open corners, which can be done
# in O(m^2) time by considering each pair of open spaces. Those two spaces form
# either the side of a square, or the diagonally opposing points of a square.
# Either way, I can calculate the other two points.
#
# Note that this overcounts squares that have more than 2 open corners, but
# that's okay: we can adjust for multiplicity afterwards.
#
# Also note that the logic for part 1 is similar but we must exclude squares
# that are not grid aligned.

import sys

grid = [line.strip() for line in sys.stdin]
size = len(grid)
assert all(len(row) == size for row in grid)  # only support squares for now

ground = {(x, y) for y, row in enumerate(grid) for x, ch in enumerate(row) if ch == '.'}

def Solve(part):
    assert part in (1, 2)

    # Count number of squares that have at least one open corner.
    count1 = 0
    for x, y in ground:
        u = size - 1 - x
        v = size - 1 - y
        # Part 1: grid aligned squares
        if part == 1:
            count1 += min(u, v) + min(x, v) + min(u, y) + min(x, y)
        else:
            count1 += x*u + y*v + size - 1

    # counts[n] is number of squares with n empty corners (2 <= n <= 4)
    counts = [0]*5
    def Add(*square):
        if all(0 <= x < size and 0 <= y < size for x, y in square):
            counts[sum(p in ground for p in square)] += 1

    # Enumerate all squares with _at least_ 2 rectangles. Avoid overcounting.
    for x1, y1 in ground:
        for x2, y2 in ground:
            dx = x2 - x1
            dy = y2 - y1
            if dx == 0 and dy == 0:
                continue

            # Common side
            if part == 2 or (dx == 0 or dy == 0):
                Add((x1, y1), (x2, y2), (x1 - dy, y1 + dx), (x2 - dy, y2 + dx))

            # Avoid double counting diagonal
            if dx < 0 or (dx == 0 and dy < 0):
                continue

            if part == 1 and dx != dy and dx != -dy:
                continue

            if (dx + dy) % 2 != 0:
                continue

            # Diagonal
            x3 = x1 + x2 + dy
            y3 = y1 + y2 - dx
            x4 = x1 + x2 - dy
            y4 = y1 + y2 + dx
            assert x3%2 == y3%2 == x4%2 == y4%2
            if x3%2 == y3%2 == x4%2 == y4%2 == 0:
                    Add((x1, y1), (x3//2, y3//2), (x2, y2), (x4//2, y4//2))

    # Adjust for overcounting: each square with n open corners was counted once
    # for each pair of open corners, so n*(n - 1)/2 times.
    for n in range(2, len(counts)):
        multiplicity = n*(n - 1)//2
        assert counts[n] % multiplicity == 0
        counts[n] //= multiplicity

    # Start with number of squares if all cells were populated by trees:
    if part == 1:
        # https://oeis.org/A000330 square pyramidal numbers
        answer = (size - 1) * (size) * (2*size - 1)//6
    else:
        # https://oeis.org/A002415 4-dimensional pyramidal numbers
        answer = size**2 * (size**2 - 1) // 12

    # Subtract number of squares that have at least one empty corner
    answer -= count1 - counts[2] - 2*counts[3] - 3*counts[4]

    return answer

print(Solve(part=1))
print(Solve(part=2))
