import sys

grid = [list(line.strip()) for line in sys.stdin]
H = len(grid)
W = len(grid[0])

def Check(r, c):
    return 0 <= r < H and 0 <= c < W and grid[r][c] == '#'

answer1 = 0
answer2 = 0
for r in range(H):
    for c in range(W):
        if grid[r][c] == '#':
            for dr in range(H - r):
                for dc in range(1, W - c):
                    if Check(r + dr, c + dc) and Check(r + dc, c - dr) and Check(r + dr + dc, c + dc - dr):
                        answer1 += dr == 0
                        answer2 += 1
print(answer1)
print(answer2)
