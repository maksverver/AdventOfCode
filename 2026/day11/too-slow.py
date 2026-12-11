# This was my initial attempt to solve Day 11 part 2.
# It evolved into ../11-alt.py

import sys

values = {2026}

lines = list(sys.stdin)
for line in reversed(lines):
    words = line.split()

    if words[3] == '+':
        arg = int(words[4])
        prev = lambda acc: acc - arg
    elif words[3] == '-':
        arg = int(words[2])
        prev = lambda acc: arg - acc
    else:
        assert False

    if len(words) == 5:
        cond = lambda _: True
    else:
        assert len(words) == 9
        bound = int(words[8])
        if words[7] == '<':
            cond = lambda acc: acc < bound
        elif words[7] == '>':
            cond = lambda acc: acc > bound
        else:
            assert False

    prev_values = set()
    for v in values:
        u = prev(v)
        if cond(u):
            prev_values.add(u)
        if not cond(v):
            prev_values.add(v)
    values = prev_values
    print(sorted(values))

print(len(values))
