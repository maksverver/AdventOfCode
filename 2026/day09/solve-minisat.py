# Requires `minisat` to be installed!

# Also you may need to customize these file locations

CNF_FILENAME = '/tmp/cnf.txt'
SOL_FILENAME = '/tmp/sol.txt'


import subprocess
import sys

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

def Infer(grid=grid):

    todo = {p for p, ch in grid.items() if ch == '.'}

    while todo:
        r, c = p = todo.pop()
        assert grid[p] == '.'

        def Set(ch):
            assert grid[p] == '.'
            grid[p] = ch
            for q in ((r - 1, c), (r, c - 1), (r + 1, c), (r, c + 1)):
                if grid.get(q, '#') == '.':
                    todo.add(q)

        up = grid.get((r - 1, c), '#')
        dn = grid.get((r + 1, c), '#')
        lf = grid.get((r, c - 1), '#')
        rg = grid.get((r, c + 1), '#')
        if up in 'LJ-': up = '#'
        if dn in 'F7-': dn = '#'
        if lf in '7J|': lf = '#'
        if rg in 'FL|': rg = '#'

        blocked = (up == '#') + (dn == '#') + (lf == '#') + (rg == '#')
        if blocked > 2:
            # this never happens in the official testdata
            Set('#')

        elif blocked == 2:
            if up != '#' and lf != '#': Set('J')
            if up != '#' and rg != '#': Set('L')
            if dn != '#' and lf != '#': Set('7')
            if dn != '#' and rg != '#': Set('F')
            if up != '#' and dn != '#': Set('|')
            if lf != '#' and rg != '#': Set('-')

        elif blocked < 2:
            if up not in '#.' and lf not in '#.': Set('J')
            if up not in '#.' and rg not in '#.': Set('L')
            if dn not in '#.' and lf not in '#.': Set('7')
            if dn not in '#.' and rg not in '#.': Set('F')
            if up not in '#.' and dn not in '#.': Set('|')
            if lf not in '#.' and rg not in '#.': Set('-')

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

# Part 2: express solution as SAT and use minisat to solve it
SYMBOLS = '#|-F7LJ'

def Var(r, c, ch):
    return (r*W + c)*len(SYMBOLS) + SYMBOLS.index(ch) + 1

def DecodeVar(i):
    assert i > 0
    i -= 1
    ch = SYMBOLS[i % len(SYMBOLS)]
    i //= len(SYMBOLS)
    c = i % W
    i //= W
    r = i
    return (r, c, ch)

def BuildSat(grid=grid):

    open_up = 'LJ|'
    open_dn = 'F7|'
    open_lf = '7J-'
    open_rg = 'FL-'
    clos_up = 'F7-#'
    clos_dn = 'LJ-#'
    clos_lf = 'FL|#'
    clos_rg = '7J|#'

    clauses = []

    for (r, c), ch in grid.items():
        if ch == '.':
            # Can place anything but a new obstruction
            allowed = set(SYMBOLS) - {'#'}
        else:
            # Only this symbol is allowed
            allowed = {ch}

        # Disallow symbols that cross the edge of the board
        if (r - 1, c) not in grid: allowed -= set(open_up)
        if (r + 1, c) not in grid: allowed -= set(open_dn)
        if (r, c - 1) not in grid: allowed -= set(open_lf)
        if (r, c + 1) not in grid: allowed -= set(open_rg)

        # Must place one allowed symbol
        assert allowed
        clauses.append([Var(r, c, ch) for ch in allowed])

        # Cannot place any other symbols
        for ch in SYMBOLS:
            if ch not in allowed:
                clauses.append([-Var(r, c, ch)])

        # Cannot place more than one
        for x in allowed:
            for y in allowed:
                if x < y:
                    clauses.append([-Var(r, c, x), -Var(r, c, y)])

        # Encode connection constraints
        for ch in SYMBOLS:
            # if ch = F then up/dn/lf/rg cannot be any of the these characters
            if   ch == 'F': (up, dn, lf, rg) = (open_dn, clos_up, open_rg, clos_lf)
            elif ch == 'L': (up, dn, lf, rg) = (clos_dn, open_up, open_rg, clos_lf)
            elif ch == 'J': (up, dn, lf, rg) = (clos_dn, open_up, clos_rg, open_lf)
            elif ch == '7': (up, dn, lf, rg) = (open_dn, clos_up, clos_rg, open_lf)
            elif ch == '-': (up, dn, lf, rg) = (open_dn, open_up, clos_rg, clos_lf)
            elif ch == '|': (up, dn, lf, rg) = (clos_dn, clos_up, open_rg, open_lf)
            elif ch == '#': (up, dn, lf, rg) = (open_dn, open_up, open_rg, open_lf)
            else: assert False
            clauses.extend([[-Var(r, c, ch), -Var(r - 1, c, x)] for x in up if (r - 1, c) in grid])
            clauses.extend([[-Var(r, c, ch), -Var(r + 1, c, x)] for x in dn if (r + 1, c) in grid])
            clauses.extend([[-Var(r, c, ch), -Var(r, c - 1, x)] for x in lf if (r, c - 1) in grid])
            clauses.extend([[-Var(r, c, ch), -Var(r, c + 1, x)] for x in rg if (r, c + 1) in grid])

    return clauses

clauses = BuildSat()

def EncodeClause(clause):
    return ' '.join(map(str, clause)) + ' 0\n'

def EncodeClauses(clauses):
    return ''.join(map(EncodeClause, clauses))

clause_cache_count = 0
clause_cache_data  = ''

def RunSat(clauses=clauses, grid=None):
    # Optimization: assume clauses are only appened to, never changed.
    global clause_cache_data, clause_cache_count
    clause_cache_data += EncodeClauses(clauses[clause_cache_count:])
    clause_cache_count = len(clauses)

    with open(CNF_FILENAME, 'wt') as f:
        print('p','cnf', len(SYMBOLS)*W*H, len(clauses), file=f)
        f.write(clause_cache_data)

    subprocess.run(['minisat', CNF_FILENAME, SOL_FILENAME], stdout=subprocess.DEVNULL)

    with open(SOL_FILENAME, 'rt') as f:
        line = f.readline().strip()
        if line == 'UNSAT':
            #print(f'minisat failed to find a solution! (run minisat {CNF_FILENAME} for details)', file=sys.stderr)
            return None
        if line != 'SAT':
            print(f'minisat gave unexpected output (check {SOL_FILENAME} for details)', file=sys.stderr)
            sys.exit(1)
            return None

        vars = [int(i) for i in f.readline().split()]
        last = vars.pop()
        assert last == 0

    if grid is None:
        grid = {}
    for v in vars:
        assert v != 0
        if v > 0:
            r, c, ch = DecodeVar(v)
            if grid.get((r, c), '.') == '.':
                grid[r, c] = ch
            else:
                assert grid[r, c] == ch
    return grid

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

def FindLoop(grid, start):
    dir = START_DIR[grid[start]]
    p = start
    loop = []
    while True:
        loop.append(p)
        dir = NEXT_DIR[dir][grid[p]]
        p = Step(p, dir)
        if p == start:
            break
    return loop

def FindLoops(grid):
    loops = []
    visited = set()
    for p, ch in grid.items():
        if ch != '#' and p not in visited:
            loop = FindLoop(grid, p)
            loops.append(loop)
            old = len(visited)
            visited.update(loop)
            assert len(visited) == old + len(loop)
    return loops

def GenerateSolutions():
    while True:
        sol = RunSat(clauses)
        if sol is None:
            break

        loops = FindLoops(sol)
        assert len(loops) > 0
        print(f'{len(loops)} loops left', file=sys.stderr)

        if len(loops) == 1:
            yield sol

        for loop in loops:
            clauses.append([-Var(r, c, sol[r, c]) for r, c in loop if grid[r, c] == '.'])

sol_it = GenerateSolutions()
solution = next(sol_it)
#SaveGrid('solution.txt', solution)
print(CalcCost(solution))  # answer to part 2

# Optional: verify uniqueness
try:
    solution2 = next(sol_it)
    SaveGrid('solution-1.txt', solution)
    SaveGrid('solution-2.txt', solution2)
    print('Solution is not unique!', file=sys.stderr)
    sys.exit(1)
except StopIteration:
    print('Solution is unique', file=sys.stderr)
    pass
