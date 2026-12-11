# Solution that is too slow for part 2 on the official input.
# It's based on recursive backtracking: it starts from the topleft then follows
# the existing characters until it hits a '.', which then gets filled in with
# all options, until we hit a loop.
#
# It doesn't find a solution in a reasonable amount of time; perhaps it could
# be made to work with more aggressive pruning of unsolvable states, but my
# other approach (in ../09.py) seems to work better anyway.

import sys

open_up = 'LJ|'
open_dn = 'F7|'
open_lf = '7J-'
open_rg = 'FL-'
clos_up = 'F7-#'
clos_dn = 'LJ-#'
clos_lf = 'FL|#'
clos_rg = '7J|#'

grid = {(r, c): ch
        for r, line in enumerate(sys.stdin)
        for c, ch in enumerate(line.strip())}

W = max(c + 1 for _, c in grid)
H = max(r + 1 for r, _ in grid)

assert all((r, c) in grid for r in range(H) for c in range(W))

def PrintGrid(grid=grid, file=sys.stdout):
    for r in range(H):
        print(''.join(grid[r,c] for c in range(W)), file=file)

def SaveGrid(grid, filename):
    with open(filename, 'wt') as f:
        PrintGrid(grid, f)

todo = {p for p, ch in grid.items() if ch == '.'}

def Neighbors(p):
    r, c = p
    return ((r - 1, c), (r, c - 1), (r + 1, c), (r, c + 1))

def Set(p, ch):
    assert grid[p] == '.'
    grid[p] = ch
    for q in Neighbors(p):
        if grid.get(q, '#') == '.':
            todo.add(q)

# maybe todo: cache to optimize?
def Options(grid, p):
    ch = grid[p]
    if ch == '#': return set()
    if ch != '.': return {ch}
    r, c = p
    ch_up = grid.get((r - 1, c), '#')
    ch_dn = grid.get((r + 1, c), '#')
    ch_lf = grid.get((r, c - 1), '#')
    ch_rg = grid.get((r, c + 1), '#')

    must_up = ch_up in open_dn
    must_dn = ch_dn in open_up
    must_lf = ch_lf in open_rg
    must_rg = ch_rg in open_lf

    can_up = must_up or ch_up == '.'
    can_dn = must_dn or ch_dn == '.'
    can_lf = must_lf or ch_lf == '.'
    can_rg = must_rg or ch_rg == '.'

    options = set()
    if can_up and can_dn and not must_lf and not must_rg: options.add('|')
    if can_up and can_lf and not must_dn and not must_rg: options.add('J')
    if can_up and can_rg and not must_dn and not must_lf: options.add('L')
    if can_dn and can_lf and not must_up and not must_rg: options.add('7')
    if can_dn and can_rg and not must_up and not must_lf: options.add('F')
    if can_lf and can_rg and not must_up and not must_dn: options.add('-')
    return options


def Infer(grid=grid):

    while todo:
        p = todo.pop()
        assert grid[p] == '.'

        opts = Options(grid, p)

        if len(opts) == 0:
            Set(p, '#')
            assert False  # this never happens in the official testdata

        if len(opts) == 1:
            # Only one option!
            Set(p, opts.pop())

def CalcCost(grid=grid):
    cost = {
        '|' :  2,
        '-' :  3,
        'F' :  5,
        '7' :  7,
        'L' : 11,
        'J' : 13,
        '.' :  0,
        '#' :  0}
    return sum((1 + r + 1000*c)*cost[ch] for (r, c), ch in grid.items())

# Part 1: infer symbols from neighbors
print(Options(grid, (0, 0)))
Infer()
print(Options(grid, (0, 1)))
print(CalcCost())

# Part 2: Find a single loop

UP = ( -1,  0)
DN = (  1,  0)
LF = (  0, -1)
RG = (  0,  1)

START_DIR = {
    'F': UP,
    'J': LF,
    'L': LF,
    '7': DN,
    '-': RG,
    '|': UP,
}

NEXT_DIR = {
    UP: { '|': UP, 'F': RG, '7': LF },
    DN: { '|': DN, 'J': LF, 'L': RG },
    RG: { '-': RG, 'J': UP, '7': DN },
    LF: { '-': LF, 'F': DN, 'L': UP },
}

def Step(p, dir):
    r, c = p
    dr, dc = dir
    return (r + dr, c + dc)

def FollowPath(grid, start_p, start_dir):
    steps = 0
    p, dir = start_p, start_dir
    while True:
        new_dir = NEXT_DIR[dir].get(grid[p])
        if new_dir is None:
            return (p, dir, steps)
        dir = new_dir
        p = Step(p, dir)
        steps += 1
        if (p, dir) == (start_p, start_dir):
            return (p, dir, steps)  # loop found!

max_loop_size = sum(ch != '#' for ch in grid.values())

def CheckConsistent(grid, p):
    for q in Neighbors(p):
        if grid.get(q, '#') == '.' and not Options(grid, p):
            return False
    return True

def ConstructLoop(grid, p, dir):

    while True:
        new_p, new_dir, steps = FollowPath(grid, p, dir)
        if (new_p, new_dir) == (p, dir):
            return steps == max_loop_size

        p, dir = new_p, new_dir
        if grid[p] != '.':
            return False

        for ch in Options(grid, p):
            assert NEXT_DIR[dir][ch]
            grid[p] = ch
            # TODO only check neighbors?
            if not CheckConsistent(grid, p):
                continue

            if ConstructLoop(grid, p, dir):
                return True
        grid[p] = '.'
        return False

p, dir = next((p, START_DIR[ch]) for p, ch in grid.items() if ch in START_DIR)
if ConstructLoop(grid, p, dir):
    print('ok')
    PrintGrid()
    print(CalcCost(grid))
else:
    print('failed')
