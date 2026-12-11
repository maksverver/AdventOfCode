from random import randint, choice

CHARS = 'roygbv'

def GenUpToLen(chars, max_len):
    if chars and len(chars) <= 6 or randint(0, 3) == 0:
        print(''.join(chars))
    if len(chars) < max_len:
        for ch in CHARS:
            chars.append(ch)
            GenUpToLen(chars, max_len)
            chars.pop()

def GenFromMask(mask, len):
    letters = [ch for i, ch in enumerate(CHARS) if mask & (1 << i)]
    print(''.join(choice(letters) for _ in range(len)))

GenUpToLen([], 7)

for mask in range(2**6):
    if mask.bit_count() >= 2:
        GenFromMask(mask, randint(1, 10000))
    if mask.bit_count() == 6:
        GenFromMask(mask, 100000)
