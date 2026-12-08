import sys

seed = sys.stdin.readline().removeprefix('Seed:').strip()
start = int(sys.stdin.readline().removeprefix('Password start:'))
length = int(sys.stdin.readline().removeprefix('Password length:'))

def Part1():
    s = seed
    i = 0
    n = 1
    while start + length - 1 > len(s):
        s += s[i:i + n][::-1]
        i += 1
        n += 1
    return s[start - 1:start + length - 1]

def OrigIndex(j):
    while j >= len(seed):
        s = len(seed)
        i = 0
        n = 1
        while j >= s:
            s += n
            i += 1
            n += 1
        j = (i - 1) + (s - 1 - j)
    return j

def Part2(add=100000000000000):
    return ''.join(seed[OrigIndex(i + add)] for i in range(start - 1, start + length - 1))

print(Part1())
print(Part2())

assert Part1() == Part2(add=0)
