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

code = sys.stdin.readline().strip()
print(Distance(code))
print(Distance(sorted(code, key=lambda ch: -order.index(ch) % len(order))))
