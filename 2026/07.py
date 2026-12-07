import re
import sys

# Parse input. For each line we parse one clause involving 1, 2 or 3 variables.
clauses = []
for lineno, line in enumerate(sys.stdin, 1):
    m = re.match(r'^(\w+) is at (\d+),(\d+)$', line)
    if m:
        a, x, y = m.groups()
        clauses.append({a: 1, 'x': int(x), 'y': int(y)})
        continue
    m = re.match(r'^(\w+) is ([+-]\d+),([+-]\d+) from (\w+)$', line)
    if m:
        a, dx, dy, b = m.groups()
        clauses.append({a: 1, b: -1, 'x': int(dx), 'y': int(dy)})
        continue
    m = re.match(r'^(\w+) is between (\w+) and (\w+)$', line)
    if m:
        a, b, c = m.groups()
        clauses.append({a: 2, b: -1, c: -1})
        continue

    print(f'Invalid input at line {lineno}: {line.rstrip('\n')}', file=sys.stderr)
    sys.exit(1)

# Build a matrix with one row for each clause, one column for each variable, and
# augmented with two value columns: one column for the x and y coordinates each.
variables = sorted(set(var for clause in clauses for var in clause if var not in ('x', 'y')))
var_index = {k: i for i, k in enumerate(variables + ['x', 'y'])}
matrix = []
for clause in clauses:
    row = [0.0]*len(var_index)
    for k, v in clause.items():
        row[var_index[k]] = v
    matrix.append(row)

# Gauss-Jordan elimination.
for j in range(len(variables)):
    # Find a pivot row for the j-th column: a row such that the first nonzero
    # value appears at index j.
    for i, row in enumerate(matrix):
        if row[j] != 0 and all(row[k] == 0 for k in range(j)):
            break
    else:
        #print(f'No pivot row found for column {j} ({variables[j]}) -- skipping', file=sys.stderr)
        continue

    # Normalize the row so the leading value becomes 1, by dividing by the pivot
    row = matrix[i]
    if row[j] != 1:
        for k in range(len(row)):
            if k != j:
                row[k] /= row[j]
        row[j] = 1

    # Now clear the rest of the column, by subtracting the pivot row from each
    # other row that has a nonzero value in the column:
    for row2 in matrix:
        if row2[j] != 0 and row2 is not row:
            for k in range(len(row2)):
                if k != j:
                    row2[k] -= row[k] * row2[j]
            row2[j] = 0

# Print the locations of the SHOVEL (part 1) and the X (part 2)
for var in ('SHOVEL', 'X'):
    j = var_index[var]
    for row in matrix:
        if row[j] == 1 and all(row[k] == 0 for k in range(len(variables)) if k != j):
            x, y = row[-2:]
            assert x == int(x) and y == int(y)
            print(int(x), int(y), sep=',')
            break
    else:
        print('Variable {var} is indeterminate!')
