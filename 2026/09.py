import sys

grid = {(r, c): ch
        for r, line in enumerate(sys.stdin)
        for c, ch in enumerate(line.strip())}

# def PrintGrid(grid=grid, file=sys.stdout):
#     W = max(c + 1 for _, c in grid)
#     H = max(r + 1 for r, _ in grid)
#     for r in range(H):
#         print(''.join(grid[r,c] for c in range(W)), file=file)
#
# def SaveGrid(grid, filename):
#     with open(filename, 'wt') as f:
#         PrintGrid(grid, f)

def Options(p):
    ch = grid[p]
    if ch == '#': return set()
    if ch != '.': return {ch}
    r, c = p
    ch_up = grid.get((r - 1, c), '#')
    ch_dn = grid.get((r + 1, c), '#')
    ch_lf = grid.get((r, c - 1), '#')
    ch_rg = grid.get((r, c + 1), '#')

    must_up = ch_up in 'F7|'
    must_dn = ch_dn in 'LJ|'
    must_lf = ch_lf in 'FL-'
    must_rg = ch_rg in '7J-'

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

def Neighbors(p):
    r, c = p
    return ((r - 1, c), (r, c - 1), (r + 1, c), (r, c + 1))

def Infer():
    todo = {p for p, ch in grid.items() if ch == '.'}

    def Set(p, ch):
        assert grid[p] == '.'
        grid[p] = ch
        for q in Neighbors(p):
            if grid.get(q, '#') == '.':
                todo.add(q)

    while todo:
        p = todo.pop()
        assert grid[p] == '.'
        opts = Options(p)
        if len(opts) == 0:
            Set(p, '#')
            assert False  # this never happens in the official testdata
        if len(opts) == 1:
            ch, = opts
            Set(p, ch)  # only one choice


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
Infer()
print(CalcCost())

# Part 2: Fill in the empty spaces so the trace forms a single loop

UP = (-1,  0)
DN = ( 1,  0)
LF = ( 0, -1)
RG = ( 0,  1)

START_DIR = {
    'F': RG,
    'J': LF,
    'L': RG,
    '7': LF,
    '-': RG,
    '|': DN,
}

NEXT_DIR = {
    UP: { '|': UP, 'F': RG, '7': LF },
    DN: { '|': DN, 'J': LF, 'L': RG },
    RG: { '-': RG, 'J': UP, '7': DN },
    LF: { '-': LF, 'F': DN, 'L': UP },
}

def Add(p, q):
    r1, c1 = p
    r2, c2 = q
    return (r1 + r2, c1 + c2)

def FollowPath(grid, start_p):
    start_dir = START_DIR[grid[start_p]]
    p, dir = start_p, start_dir
    steps = 0
    while True:
        steps += 1
        p = Add(p, dir)
        ch = grid[p]
        if ch == '.': return (steps, False)  # end of path reached
        dir = NEXT_DIR[dir][ch]
        if (p, dir) == (start_p, start_dir): return (steps, True)  # loop found

max_loop_size = sum(ch != '#' for ch in grid.values())

def Search():
    candidates = [(p, Options(p)) for p, ch in grid.items() if ch == '.']
    p, opts = min(candidates, key=lambda po: len(po[1]))
    if not opts:
        return False

    for ch in opts:
        grid[p] = ch
        size, loop = FollowPath(grid, p)
        if (loop and size == max_loop_size) or (not loop and Search()):
            return True

    grid[p] = '.'
    return False

sys.setrecursionlimit(sum(ch == '.' for ch in grid.values()) + 100)

if not Search():
    print('No solution found!', file=sys.stderr)
    sys.exit(1)

print(CalcCost(grid))
