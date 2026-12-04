#!/usr/bin/env python3

from random import randrange
import sys

if 0:
    size = 8
    grid = [['#' for c in range(size)] for r in range(size)]
    for row in grid:
        print(''.join(row))

def Gen(size, to_add, ground, tree, output):
    grid = [[ground for c in range(size)] for r in range(size)]

    added = 0
    while added < to_add // 2:
        r1 = randrange(0, size)
        c1 = randrange(0, size)
        d = randrange(0, size)
        r2 = r1 + d
        c2 = c1 + d
        if (0 <= min(r1, c1, r2, c2) and max(r1, c1, r2, c2) < size):
            grid[r1][c1] = grid[r1][c2] = grid[r2][c1] = grid[r2][c2] = tree
            added += 1
    while added < to_add:
        r1 = randrange(0, size)
        c1 = randrange(0, size)
        dr = randrange(0, size)
        dc = randrange(0, size)
        r2 = r1 + dr
        c2 = c1 + dc
        r3 = r1 + dc
        c3 = c1 - dr
        r4 = r2 + dc
        c4 = c2 - dr
        if (0 <= min(r1, c1, r2, c2, r3, c3, r4, c3) and
                max(r1, c1, r2, c2, r3, c3, r4, c3) < size):
            grid[r1][c1] = grid[r2][c2] = grid[r3][c3] = grid[r4][c4] = tree
            added += 1

    for row in grid:
        print(''.join(row), file=output)

#with open('aoc-2026-day-03-challenge-1.txt', 'xt') as f:
#    Gen(100, 100, '#', '.', f)
#
#with open('aoc-2026-day-03-challenge-2.txt', 'xt') as f:
#    Gen(333, 333, '#', '.', f)
#
#with open('aoc-2026-day-03-challenge-3.txt', 'xt') as f:
#    Gen(1000, 1000, '#', '.', f)

with open('aoc-2026-day-03-challenge-4.txt', 'xt') as f:
    Gen(2000, 2000, '#', '.', f)
