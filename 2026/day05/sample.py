def next(i):
    # [9] [*9] [/2] [1->9] [oct] [bksp]
    yield 10*i + 9
    yield i*9
    yield i//2
    yield int(str(i).replace('1', '9'))
    yield int(oct(i).removeprefix('0o'))
    yield i // 10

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
