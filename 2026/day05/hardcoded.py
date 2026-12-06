# [/3] [1->9] [1] [*5] [6] [bksp] [0->8] [oct] [*7]
def next(i):
    yield i // 3
    yield int(str(i).replace('1', '9'))
    yield 10*i + 1
    yield 5*i
    yield 10*i + 6
    yield i // 10
    yield int(str(i).replace('0', '8'))
    yield int(oct(i).removeprefix('0o'))
    yield i * 7

# part 1
seen = {0}
for _ in range(3):
    seen |= {j for i in seen for j in next(i)}
print(sum(seen))

# part 2
seen = {0}
todo = [0]
for i in todo:
    for j in next(i):
        if j < 10000 and j not in seen:
            seen.add(j)
            todo.append(j)
print(sum(seen))
