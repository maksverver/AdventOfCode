#!/usr/bin/env python3

from random import randint, randrange, choice, sample
from math import log, floor
import sys

def SplitChunks(s, k):
    assert k > 0

    i = 0
    for j in sorted(sample(range(1, len(s)), k - 1)):
        yield s[i:j]
        i = j
    yield s[i:]

def GenMethod1(n=10000, r=25):

    p = randint(n//3, 2*n//3)

    print(f'{n=} {r=} {p=}', file=sys.stderr)
    chars = [choice('roygbv') for _ in range(p)]
    while chars[-1] == chars[0]:
        chars[-1] = choice('roygbv')

    chars = [chars[i % p] if randint(0, 25) == 0 else '?' for i in range(n)]
    return ''.join(chars)

def GenMethod2(n=10000):

    p = randint(n//3, 2*n//3)
    print(f'{p=}', file=sys.stderr)

    base = [choice('roygbv') for _ in range(p)]
    while base[-1] == base[0]:
        base[-1] = choice('roygbv')

    chars = ['?']*n

    for x in range(1, p):
        while True:
            j = randrange(x, n)
            i = j - (randrange(j // x) + 1) * x
            if base[i % p ] != base[j % p]:
                break
        chars[i] = base[i % p]
        chars[j] = base[j % p]
    return ''.join(chars)

def WriteFile(filename, s):
    with open(filename, 'xt') as f:
        for line in SplitChunks(s, 100):
            print(line, file=f)

WriteFile('aoc-2026-day-04-challenge-1.txt', GenMethod1(50_000))
WriteFile('aoc-2026-day-04-challenge-2.txt', GenMethod2(50_000))
WriteFile('aoc-2026-day-04-challenge-3.txt', GenMethod1(2_000_000))
WriteFile('aoc-2026-day-04-challenge-4.txt', GenMethod2(2_000_000))
