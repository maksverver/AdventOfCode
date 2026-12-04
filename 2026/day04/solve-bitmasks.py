# Creates a bitmask where the i-th bit is 1 if s[i] == letter.
# This is implemented recursively for efficiency: the more obvious for-loop
# based implementation would take O(|s|^2) time instead.
def CreateMask(s, letter):
    if len(s) == 0:
        return 0
    if len(s) == 1:
        return int(s == letter)
    i = len(s) // 2
    return CreateMask(s[:i], letter) | (CreateMask(s[i:], letter) << i)

def Solve(s):
    letter_masks = [CreateMask(s, letter) for letter in 'roygbv']
    all_masks = sum(letter_masks)
    other_masks = [ all_masks & ~mask for mask in letter_masks]

    possible = [
        all((o & (m << p)) == 0 for o, m in zip(other_masks, letter_masks))
        for p in range(len(s))]

    for p in range(1, len(s)):
        if all(possible[q] for q in range(p, len(s), p)):
            return p
    return len(s)

import sys
lines = [line.strip() for line in sys.stdin]
print(sum(map(Solve, lines)))  # Part 1
print(Solve(''.join(lines)))   # Part 2
