# Alternate solution for Advent of Code 2026 Day 11 part 2.
#
# This works through the instructions backwards and calculates the inputs that
# map to the desired outputs. For example, if the final instruction is:
#
#   acc = acc + 1000 if acc < 2000
#
# ... then the only two values that map to 2026 are 1026 and 2026. Then for the
# preceding instruction we can calculate which input values map to those two
# intermediate values, etc.
#
# See day11/too-slow.py for the straightforward implementation of this idea.
# It works for the sample input but is too slow for the official input because
# each instruction can double the number of values (in the worst case) and the
# final answer is very high.
#
# This solution applies the same logic as too-slow.py but represents the set as
# a sequence of disjoint ranges instead, taking advantage of the fact that all
# ranges of consecutive numbers map to consecutive ranges too. We just have to
# be careful to filter and merge the ranges correctly.

from math import inf
import re
import sys

PATTERN = re.compile(r'^acc = (acc ([+]) (-?[0-9]+)|(-?[0-9]+) (-) acc)( if acc ([<>]) (-?[0-9]+))?$')

# Parse a line into an instruction (op, arg, lower_bound, upper_bound)
# e.g. "acc = acc + 123 if acc > 45" becomes ('+', 123, 46, inf)
def Parse(line):
    m = re.match(PATTERN, line)
    assert m
    g = m.groups()
    op  = g[1] or g[4]
    arg = int(g[2] or g[3])
    lb  = int(g[7]) + 1 if g[6] == '>' else -inf
    ub  = int(g[7])     if g[6] == '<' else +inf
    return (op, arg, lb, ub)

instructions = [Parse(line) for line in sys.stdin]

def Part1(acc):
    for op, arg, lb, ub in instructions:
        if not lb <= acc < ub: continue
        if op == '+': acc = acc + arg
        if op == '-': acc = arg - acc
    return acc

# Part 1: evaluate the program with 2026 as the input value
print(Part1(2026))

def MergeRanges(a, b):
    if not a: return b
    if not b: return a
    stack = sorted(a + b, reverse=True)
    res = []
    lo1, hi1 = stack.pop()
    while stack:
        lo2, hi2 = stack.pop()
        if lo2 > hi1:
            res.append((lo1, hi1))
            lo1, hi1 = lo2, hi2
        elif hi2 > hi1:
            hi1 = hi2
    res.append((lo1, hi1))
    return res

def FilterInside(ranges, lb, ub):
    res = []
    for lo, hi in ranges:
        lo = min(max(lo, lb), ub)
        hi = min(max(hi, lb), ub)
        if lo < hi: res.append((lo, hi))
    return res

def FilterOutside(segments, lb, ub):
    a = FilterInside(segments, -inf,  lb)
    b = FilterInside(segments,  ub,  inf)
    return a + b

# Part 2: find the number of input values that evaluate to 2026
segments = [(2026, 2027)]
for op, arg, lb, ub in reversed(instructions):
    a = FilterOutside(segments, lb, ub)

    if op == '+':
        b = [(lo - arg, hi - arg) for lo, hi in segments]
    else:
        assert op == '-'
        b = [(arg + 1 - hi, arg + 1 - lo) for lo, hi in reversed(segments)]

    b = FilterInside(b, lb, ub)
    segments = MergeRanges(a, b)

print(sum(hi - lo for lo, hi in segments))
