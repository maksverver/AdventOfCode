# O(n) solution even for variable k

import sys
from collections import defaultdict
from math import prod

counts = defaultdict(int)
for i in map(int, sys.stdin):
    counts[i] += 1

items_by_count = defaultdict(list)
for i, c in counts.items():
    items_by_count[c].append(i)

# len(items_by_count) = O(sqrt(n)) so sorting takes time O(sqrt(n) log n) < O(n)
sorted_items = [i for c in sorted(items_by_count) for i in items_by_count[c]]

print(prod(sorted_items[-3:]))
print(prod(sorted_items[:+3]))
