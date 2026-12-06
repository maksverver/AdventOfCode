#!/usr/bin/env python3

from random import shuffle, randint
import sys

global_targets = {
    1: (47,30),
    2: (29,59),
    3: (56,35),
}

answer2_id = 2026

def shuffled(seq):
    l = list(seq)
    shuffle(l)
    return l

def GenOtherIds(n, exclude_ids):
    res = []
    next_id = 0
    for _ in range(n):
        next_id += 1
        while next_id in exclude_ids:
            print('skipping', next_id, file=sys.stderr)
            next_id += 1
        res.append(next_id)
    return res

def GenRandom(h, w, transform, answer1, answer2, file):
    assert answer2 not in global_targets.values()
    targets = { v: transform(p) for v, p in global_targets.items() }
    targets[answer2_id] = transform(answer2)

    min_r = min(r for r, _ in targets.values())
    min_c = min(c for _, c in targets.values())
    max_r = max(r for r, _ in targets.values())
    max_c = max(c for _, c in targets.values())

    dr = randint(-min_r, h - 1 - max_r)
    dc = randint(-min_c, w - 1 - max_c)
    print(f'{dr=} {dc=}', file=sys.stderr)
    targets = { v: (r + dr, c + dc) for v, (r, c) in targets.items() }

    assert h % 2 == 1 and w % 2 == 1
    center = (h // 2), (w // 2)
    assert answer1 not in targets
    assert center not in targets.values()  # could happen randomly (but should be rare)
    targets[answer1] = center

    # Build h x w grid and select random subset of directed edges
    adj = [ [] for _ in range(h*w) ]
    def AddEdge(i, j):
        (i, j) = shuffled((i, j))
        adj[i].append(j)
    for r in range(h):
        for c in range(w):
            i = w*r + c
            if c + 1 < w:
                AddEdge(i, i + 1)
            if r + 1 < h:
                AddEdge(i, i + w)

    # Assign random ids
    ids = [None]*(h*w)
    print(targets, f'{h=}, {w=}', file=sys.stderr)
    for id, (r, c) in targets.items():
        assert 0 <= r < h and 0 <= c < w
        assert ids[r*w + c] is None
        ids[r*w + c] = id
    rest_ids = shuffled(GenOtherIds(h*w - len(targets), targets))
    for i, id in enumerate(ids):
        if id is None:
            ids[i] = rest_ids.pop()
    assert not rest_ids

    if 0:
        for i, j in enumerate(ids):
            print(i, j)

    # Print input
    for i, js in shuffled(enumerate(adj)):
        if js:
            print(str(ids[i]) + '-' + ','.join(str(ids[j]) for j in shuffled(js)), file=file)

if 0:
    with open('aoc-2026-day-06-challenge-1.txt', 'xt') as f:
        GenRandom( 201,  201, lambda p: (-p[1],  p[0]),   12345, ( 67,  89), file=f)
    with open('aoc-2026-day-06-challenge-2.txt', 'xt') as f:
        GenRandom( 701,  901, lambda p: (-p[0],  -p[1]),  314159, (265, 358), file=f)
    with open('aoc-2026-day-06-challenge-3.txt', 'xt') as f:
        GenRandom(2001, 1999, lambda p: ( p[1],  p[0]), 2718281, (828, 459), file=f)

if 1:
    GenRandom(49, 49, lambda p: (p[0], p[1]),  10, (20, 30), file=sys.stdout)
