import numpy as np
from scipy.signal import fftconvolve

# Convolution-based implementaiton that runs in O(n log n) thanks to
# fftconvolve(), but is relatively slow on smaller testcases because of high
# constant factors.
def Solve(s):
    n = len(s)
    s = np.fromiter(s, dtype='U1')
    letters = [s == letter for letter in 'roygbv?']
    wildcards = letters.pop()

    conflicts = sum(
        fftconvolve(np.flip(mask), ~(wildcards | mask))[-n:]
        for mask in letters) > 0.5

    for p in range(1, n):
        if not np.any(conflicts[p::p]):
            return p
    return n

import sys
lines = [line.strip() for line in sys.stdin]
print(sum(map(Solve, lines)))  # Part 1
print(Solve(''.join(lines)))   # Part 2
