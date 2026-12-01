from collections import Counter
import sys

counter = Counter(int(s) for s in sys.stdin)

# Part 1: product of three most common item ids
(a, _), (b, _), (c, _) = counter.most_common(3)
print(a * b * c)

# Part 2: product of three least common item ids
(x, _), (y, _), (z, _) = counter.most_common()[-3:]
print(x * y * z)
