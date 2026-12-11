#!/usr/bin/env python

from random import randint, randrange
import sys

def FindLoops(grid):
    DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # up, right, down, left
    START_DIR = {
        'F': 0,
        'J': 2,
        'L': 3,
        '7': 1,
        '-': 3,
        '|': 2,
    }
    loops = []
    visited = set()

    def Step(p, dir):
        r, c = p
        dr, dc = DIRS[dir]
        return (r + dr, c + dc)

    def FindLoop(start):
        dir = START_DIR[grid[start]]
        p = start
        loop = []
        while True:
            assert p not in visited
            visited.add(p)
            loop.append(p)
            ch = grid[p]
            if   dir == 0 and ch == '|': dir = 0
            elif dir == 0 and ch == 'F': dir = 1
            elif dir == 0 and ch == '7': dir = 3
            elif dir == 1 and ch == '-': dir = 1
            elif dir == 1 and ch == 'J': dir = 0
            elif dir == 1 and ch == '7': dir = 2
            elif dir == 2 and ch == '|': dir = 2
            elif dir == 2 and ch == 'J': dir = 3
            elif dir == 2 and ch == 'L': dir = 1
            elif dir == 3 and ch == '-': dir = 3
            elif dir == 3 and ch == 'F': dir = 2
            elif dir == 3 and ch == 'L': dir = 0
            else: assert False
            p = Step(p, dir)
            if p == start:
                break
        return loop

    for p, ch in grid.items():
        if ch != '#' and p not in visited:
            loops.append(FindLoop(p))
    return loops


def ReadGrid(filename):
    with open(filename, 'rt') as f:
        return {(r, c): ch
                for r, line in enumerate(f)
                for c, ch in enumerate(line.strip())}


def GetDimensions(grid):
    return (
        max(r + 1 for r, _ in grid),
        max(c + 1 for _, c in grid))

from PIL import Image
from colorsys import hsv_to_rgb

COLOR_START = 9
COLOR_COUNT = 240

PALETTE = [
    (0x00, 0x00, 0x00),
    (0x20, 0x20, 0x20),
    (0x40, 0x40, 0x40),
    (0x60, 0x60, 0x60),
    (0x80, 0x80, 0x80),
    (0xa0, 0xa0, 0xa0),
    (0xc0, 0xc0, 0xc0),
    (0xe0, 0xe0, 0xe0),
    (0xff, 0xff, 0xff),
] + [ tuple(round(255*v) for v in hsv_to_rgb(i/COLOR_COUNT, 0.8, 1))
      for i in range(COLOR_COUNT) ]

SPRITES4 = {
    '.': [
        '....',
        '....',
        '....',
        '....',
    ],
    '#': [
        '....',
        '.##.',
        '.##.',
        '....',
    ],
    'F': [
        '....',
        '..##',
        '.###',
        '.##.',
    ],
    'L': [
        '.##.',
        '.###',
        '..##',
        '....',
    ],
    'J': [
        '.##.',
        '###.',
        '##..',
        '....',
    ],
    '7': [
        '....',
        '##..',
        '###.',
        '.##.',
    ],
    '|': [
        '.##.',
        '.##.',
        '.##.',
        '.##.',
    ],
    '-': [
        '....',
        '####',
        '####',
        '....',
    ],
}

SPRITES6 = {
    '.': [
        '......',
        '......',
        '......',
        '......',
        '......',
        '......',
    ],
    '#': [
        '......',
        '......',
        '..##..',
        '..##..',
        '......',
        '......',
    ],
    'F': [
        '......',
        '......',
        '...###',
        '..####',
        '..##..',
        '..##..',
    ],
    'L': [
        '..##..',
        '..##..',
        '..####',
        '...###',
        '......',
        '......',
    ],
    'J': [
        '..##..',
        '..##..',
        '####..',
        '###...',
        '......',
        '......',
    ],
    '7': [
        '......',
        '......',
        '###...',
        '####..',
        '..##..',
        '..##..',
    ],
    '|': [
        '..##..',
        '..##..',
        '..##..',
        '..##..',
        '..##..',
        '..##..',
    ],
    '-': [
        '......',
        '......',
        '######',
        '######',
        '......',
        '......',
    ],
}

SPRITES6 = {
    '.': [
        '......',
        '......',
        '......',
        '......',
        '......',
        '......',
    ],
    '#': [
        '......',
        '......',
        '..##..',
        '..##..',
        '......',
        '......',
    ],
    'F': [
        '......',
        '......',
        '...###',
        '..####',
        '..##..',
        '..##..',
    ],
    'L': [
        '..##..',
        '..##..',
        '..####',
        '...###',
        '......',
        '......',
    ],
    'J': [
        '..##..',
        '..##..',
        '####..',
        '###...',
        '......',
        '......',
    ],
    '7': [
        '......',
        '......',
        '###...',
        '####..',
        '..##..',
        '..##..',
    ],
    '|': [
        '..##..',
        '..##..',
        '..##..',
        '..##..',
        '..##..',
        '..##..',
    ],
    '-': [
        '......',
        '......',
        '######',
        '######',
        '......',
        '......',
    ],
}

SPRITES8 = {
    '.': [
        '++++++++',
        '+......+',
        '+......+',
        '+......+',
        '+......+',
        '+......+',
        '+......+',
        '++++++++',
    ],
    '#': [
        '++++++++',
        '+......+',
        '+......+',
        '+..##..+',
        '+..##..+',
        '+......+',
        '+......+',
        '++++++++',
    ],
    'F': [
        '++++++++',
        '+......+',
        '+......+',
        '+...####',
        '+..#####',
        '+..##..+',
        '+..##..+',
        '+++##+++',
    ],
    'L': [
        '+++##+++',
        '+..##..+',
        '+..##..+',
        '+..#####',
        '+...####',
        '+......+',
        '+......+',
        '++++++++',
    ],
    'J': [
        '+++##+++',
        '+..##..+',
        '+..##..+',
        '#####..+',
        '####...+',
        '+......+',
        '+......+',
        '++++++++',
    ],
    '7': [
        '++++++++',
        '+......+',
        '+......+',
        '####...+',
        '#####..+',
        '+..##..+',
        '+..##..+',
        '+++##+++',
    ],
    '|': [
        '+++##+++',
        '+..##..+',
        '+..##..+',
        '+..##..+',
        '+..##..+',
        '+..##..+',
        '+..##..+',
        '+++##+++',
    ],
    '-': [
        '++++++++',
        '+......+',
        '+......+',
        '########',
        '########',
        '+......+',
        '+......+',
        '++++++++',
    ],
}

def RenderSprite(im, x, y, sprite, colors):
    for i, row in enumerate(sprite):
        for j, ch in enumerate(row):
            im.putpixel((x+j,y+i), colors[ch])



def MakeImage(grid, loops=True):
    im = Image.new('P', (W*8, H*8))
    im.putpalette([val for rgb in PALETTE for val in rgb])

    if loops:
        loops = FindLoops(grid)
        loops.sort(key=lambda l:len(l), reverse=True)
        loop_by_point = {p: i for i, loop in enumerate(loops) for p in loop}
    else:
        loop_by_point = {}

    for p in grid:
        if start_grid.get(p) == '.':
            bgcolor = 0
        else:
            bgcolor = 1
        if not loops or p not in loop_by_point:
            if start_grid.get(p) == '#':
                color = bgcolor + 1
            else:
                color = 6
        elif len(loops) == 1:
            color = COLOR_START + COLOR_COUNT//3
        else:
            color = COLOR_START + (COLOR_COUNT//3 + COLOR_COUNT * loop_by_point[p] // len(loops))%COLOR_COUNT

        r, c = p
        ch = grid[p]
        RenderSprite(im, 8*c, 8*r, SPRITES8[ch], {'.': bgcolor, '#': color, '+': 2})
    return im

if 1:
    # Make animated GIF
    start_grid = ReadGrid('../testdata/09.in')
    H, W = GetDimensions(start_grid)

    first = MakeImage(start_grid, loops=False)
    steps = [MakeImage(ReadGrid(f'step-{step}.txt'), loops=(step>0)) for step in range(9)]

    first.save("solution.gif", save_all=True, append_images=steps, duration=
                [1000]*len(steps) + [5000], loop=0, optimize=True)

# Script can also be used to visualize arbitrary grids (set loops=False if the
# state is not completely solved)
if 0:
    MakeImage(ReadGrid(f'step-8.txt'), loops=True).save('step-8.png')
