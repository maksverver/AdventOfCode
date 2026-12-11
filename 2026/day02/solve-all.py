import sys

order = 'roygbv'

def Distance(code):
    dist = 0
    last = 0
    for ch in code:
        next = order.index(ch)
        step = next - last
        if step <= 0: step += len(order)
        dist += step
        last = next
    return dist

total1 = 0
total2 = 0

total = 0
for line in sys.stdin:
    code = line.strip()
    a1 = Distance(code)
    a2 = Distance(sorted(code, key=lambda ch: -order.index(ch) % len(order)))
    total1 += a1
    total2 += a2
print(total1, total2)
