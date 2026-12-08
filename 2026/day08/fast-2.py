import hashlib
from math import floor, sqrt
import sys
from timing import timed, print_total_time

@timed
def ParseInput():
    global seed, start, length
    seed = sys.stdin.readline().removeprefix('Seed:').strip()
    start = int(sys.stdin.readline().removeprefix('Password start:'))
    length = int(sys.stdin.readline().removeprefix('Password length:'))

@timed
def Prepare(min_buffer_size):
    global buffer, buffer_reversed
    chars = list(seed)
    chars.append(chars[0])
    n = 2
    while len(chars) < min_buffer_size:
        chars.extend(chars[2*n - 2:n - 2:-1])
        n += 1
    buffer = ''.join(chars)
    buffer_reversed = buffer[::-1]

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
    if end <= len(buffer):
        output(buffer[begin:end])
        return
    if begin < len(buffer):
        GetForwards(begin, len(buffer), output)
        GetForwards(len(buffer), end, output)
        return
    n = u(begin - len(seed))
    i = len(seed) + t(n)
    j = i + n + 1
    while end > j:
        GetBackwards(n, n + (j - begin), output)
        begin = j
        n += 1
        i += n
        j += n + 1
    GetBackwards(n + (j - end), n + (j - begin), output)

def GetBackwards(begin, end, output):
    if end <= len(buffer):
        output(buffer_reversed[len(buffer) - end:len(buffer) - begin])
        return
    if begin < len(buffer):
        GetBackwards(len(buffer), end, output)
        GetBackwards(begin, len(buffer), output)
        return
    n = u(end - 1 - len(seed))
    i = len(seed) + t(n)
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

if __name__ == '__main__':
    ParseInput()
    Prepare(50_000)
    for add in (0, 10**14):
        s = SolveCase(start + add, length)
        print(s)
        print(hashlib.sha256(s.encode()).hexdigest(), file=sys.stderr)
    print_total_time()
