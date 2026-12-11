from math import inf
import re
import sys

PATTERN = re.compile(r'^acc = (acc ([+]) (-?[0-9]+)|(-?[0-9]+) (-) acc)( if acc ([<>]) (-?[0-9]+))?$')

# Parse a line into a triple (op, arg, cond) where op is '-' or '+',
# and cond is either None or (op2, arg2) where op2 is '<' or '>'.
def Parse(line):
    m = re.match(PATTERN, line)
    assert m
    g = m.groups()
    op = g[1] or g[4]
    arg = int(g[2] or g[3])
    cond = (g[6], int(g[7])) if g[6] else None
    return (op, arg, cond)

instructions = [Parse(line) for line in sys.stdin]

def Part1(acc=2026):

    def Check(cond, acc):
        if cond is None:
            return True
        op, arg = cond
        if op == '<': return acc < arg
        if op == '>': return acc > arg
        assert False

    def Apply(op, arg, acc):
        if op == '+': return acc + arg
        if op == '-': return arg - acc
        assert False

    for op, arg, cond in instructions:
        if Check(cond, acc):
            acc = Apply(op, arg, acc)
    return acc

print(Part1())

# Splits segments based on condition `cond` and returns a pair of lists (a, b),
# where `a` contains segments matching the condition, and `b` segments not
# matching.
#
# If the input segments were disjoint, at most one segment will be split, so
# len(a) + len(b) <= len(segments) + 1.
def SplitSegments(segments, cond):
    if cond is None:
        return segments, []

    a, b = [], []
    operator, bound = cond
    if operator == '<':
        for (lo, hi, k) in segments:
            if hi <= bound:
                a.append((lo, hi, k))
            elif lo >= bound:
                b.append((lo, hi, k))
            else:
                assert lo <= bound <= hi
                a.append((lo, bound, k))
                b.append((bound, hi, k))
    else:
        assert operator == '>'
        for (lo, hi, k) in segments:
            if lo >= bound + 1:
                a.append((lo, hi, k))
            elif hi <= bound + 1:
                b.append((lo, hi, k))
            else:
                assert lo <= bound + 1 <= hi
                a.append((bound + 1, hi, k))
                b.append((lo, bound + 1, k))
    return (a, b)

# Combines two lists of disjoint, sorted, non-empty segments into one.
def MergeSegments(a, b):
    c = []
    i = j = 0
    while i < len(a) and j < len(b):
        a_lo, a_hi, a_k = a[i]
        b_lo, b_hi, b_k = b[j]
        if a_lo == a_hi:
            i += 1
        elif b_lo == b_hi:
            j += 1
        elif a_hi <= b_lo:
            c.append(a[i])
            i += 1
        elif b_hi <= a_lo:
            c.append(b[j])
            j += 1
        elif a_lo < b_lo:
            c.append((a_lo, b_lo, a_k))
            a[i] = b_lo, a_hi, a_k
        elif b_lo < a_lo:
            c.append((b_lo, a_lo, b_k))
            b[j] = a_lo, b_hi, b_k
        elif a_hi < b_hi:
            c.append((a_lo, a_hi, a_k + b_k))
            i += 1
            b[j] = a_hi, b_hi, b_k
        elif b_hi < a_hi:
            c.append((b_lo, b_hi, a_k + b_k))
            j += 1
            a[i] = b_hi, a_hi, a_k
        else:
            c.append((a_lo, a_hi, a_k + b_k))
            i += 1
            j += 1
    c.extend(a[i:])
    c.extend(b[j:])
    return c

# For part 2, I calculate the outputs for all possible input values at once,
# keeping track of the input values as list segments, each segment a tuple
# (lo, hi, k) meaning each integer i such ath lo <= i < hi occurs k times.
segments = [(-inf, +inf, 1)]
for op, arg, cond in instructions:
    a, b = SplitSegments(segments, cond)

    if op == '+':
        a = [(lo + arg, hi + arg, k) for (lo, hi, k) in a]
    else:
        assert op == '-'
        a = [(arg + 1 - hi, arg + 1 - lo, k) for (lo, hi, k) in a]
        a.reverse()

    segments = MergeSegments(a, b)

print(sum(k for lo, hi, k in segments if lo <= 2026 <= hi))
