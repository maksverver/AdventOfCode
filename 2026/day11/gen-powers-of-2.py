#!/usr/bin/env python

# This test case takes an exponential amount of time and space when calculating
# backwards like ../11-alt.py does (by comparison ../11-alt.py runs fine).

n = 30
for i in reversed(range(1, n)):
    print(f'acc = acc + {-(2**i)} if acc > {2**i - 1}')
print(f'acc = acc + 2026')
