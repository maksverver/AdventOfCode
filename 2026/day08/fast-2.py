import hashlib
from math import floor, sqrt
import sys
from timing import timed

seed = sys.stdin.readline().removeprefix('Seed:').strip()
start = int(sys.stdin.readline().removeprefix('Password start:'))
length = int(sys.stdin.readline().removeprefix('Password length:'))
seed_reversed = seed[::-1]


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

def GetForwards(begin, end, output):
    m = len(seed)
    if end <= m:
        output(seed[begin:end])
        return
    if begin < m:
        GetForwards(begin, m, output)
        GetForwards(m, end, output)
        return
    n = u(begin - m)
    i = m + t(n)
    j = i + n + 1
    while end > j:
        GetBackwards(n, n + (j - begin), output)
        begin = j
        n += 1
        i += n
        j += n + 1
    GetBackwards(n + (j - end), n + (j - begin), output)

def GetBackwards(begin, end, output):
    m = len(seed)
    if end <= m:
        output(seed_reversed[m - end:m - begin])
        return
    if begin < m:
        GetBackwards(m, end, output)
        GetBackwards(begin, m, output)
        return
    n = u(end - 1 - m)
    i = m + t(n)
    j = i + n + 1
    while i > begin:
        GetForwards(n + (j - end), n + (j - i), output)
        end = i
        j -= n + 1
        i -= n
        n -= 1
    GetForwards(n + (j - end), n + (j - begin), output)

@timed
def SolveCase(start, length):
    blocks = []
    GetForwards(start - 1, start + length - 1, blocks.append)
    return ''.join(blocks)

for add in (0, 10**14):
    s = SolveCase(start + add, length)
    print(s)
    print(hashlib.sha256(s.encode()).hexdigest(), file=sys.stderr)
