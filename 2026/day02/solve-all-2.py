import sys

total1 = total2 = 0

order = 'roygbv'
for line in sys.stdin:
    program = ['roygbv'.index(ch) for ch in line.strip()]

    # Part 1
    last_val = 0
    wraps = 0
    for next_val in program:
        if next_val <= last_val:
            wraps += 1
        last_val = next_val
    answer1 = wraps*6 + last_val

    # Part 2
    end_val = 6
    for val in program:
        if val > 0 and val < end_val:
            end_val = val
    answer2 = 6*(len(program) - 1) + end_val

    total1 += answer1
    total2 += answer2

print(total1, total2)
