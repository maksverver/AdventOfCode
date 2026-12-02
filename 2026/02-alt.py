program = ['roygbv'.index(ch) for ch in input()]

# Part 1
wraps = 0
a = 0
for b in program:
    if b <= a:
        wraps += 1
    a = b
print(wraps*6 + a)

# Part 2
end_val = min(6 if val == 0 else val for val in program)
print(6*(len(program) - 1) + end_val)
