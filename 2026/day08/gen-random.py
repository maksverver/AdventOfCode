from random import randrange

def GenCase(seed_length, start, length, file):
    seed = ''.join(chr(ord('a') + randrange(0, 26)) for _ in range(seed_length))
    print('Seed:', seed, file=file)
    print('Password start:', start, file=file)
    print('Password length:', length, file=file)

with open('aoc-2026-day-08-challenge-1.txt', 'xt') as f:
    GenCase(20, 12345, 9876, f)

with open('aoc-2026-day-08-challenge-2.txt', 'xt') as f:
    GenCase(80, 123456789, 9876543, f)

with open('aoc-2026-day-08-challenge-3.txt', 'xt') as f:
    GenCase(200, 1234567890123456789, 44332211, f)
