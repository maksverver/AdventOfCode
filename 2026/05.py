import sys

def ParseButton(word):
    w = word.removeprefix('[').removesuffix(']')

    if w == 'bksp':
        return lambda i: i // 10

    if w == 'oct':
        return lambda i: int(oct(i).removeprefix('0o'))

    if w.startswith('*'):
        x = int(w.removeprefix('*'))
        return lambda i: i * x

    if w.startswith('/'):
        x = int(w.removeprefix('/'))
        return lambda i: i // x

    if '->' in w:
        s, t = w.split('->')
        return lambda i: int(str(i).replace(s, t))

    return lambda i: int(str(i) + w)


buttons = [ParseButton(word) for word in sys.stdin.readline().split()]


def Part1():
    seen = {0}
    for _ in range(3):
        seen |= {f(i) for i in seen for f in buttons}
    return sum(seen)


def Part2():
    seen = {0}
    todo = [0]
    for i in todo:
        for f in buttons:
            j = f(i)
            if j < 10000 and j not in seen:
                seen.add(j)
                todo.append(j)
    return sum(seen)


print(Part1())
print(Part2())
