import hashlib
from math import floor, sqrt
import sys
from timing import timed

seed = sys.stdin.readline().removeprefix('Seed:').strip()
start = int(sys.stdin.readline().removeprefix('Password start:'))
length = int(sys.stdin.readline().removeprefix('Password length:'))

# Let t(i) = i(i + 1)/2 = the i-th triangular number
#
#     i  =   0  1  2  3  4  5
#   t(i) =   0  1  3  6 10 15
#
def t(i):
    return i*(i + 1)//2

# Then define u(j) as the inverse, i.e. u(j) returns the lowest index i
# t(i) <= j
#
#     i  =  0  1  2  3  4  5  6  7  8  9 10
#   u(i) =  0  1  1  2  2  2  3  3  3  3  4
#
# https://oeis.org/A003056
def u(j):
    return floor((sqrt(1 + 8*j) - 1)/2)

def OrigIndex(j):
    m = len(seed)
    while j >= m:
        n = u(j - m)
        s = m + t(n + 1)
        j = n + (s - 1 - j)
    return j

@timed
def Solve(start, length):
    return ''.join(seed[OrigIndex(i)] for i in range(start - 1, start + length - 1))

for add in (0, 10**14):
    s = Solve(start + add, length)
    print(s)
    print(hashlib.sha256(s.encode()).hexdigest(), file=sys.stderr)
