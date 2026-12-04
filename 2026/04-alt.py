import sys

codes = [line.strip() for line in sys.stdin]

def HasPeriod(code, period):
    for i in range(period):
        last_ch = None
        for j in range(i, len(code), period):
            ch = code[j]
            if ch != '?' and ch != last_ch:
                if last_ch is None:
                    last_ch = ch
                else:
                    return False
    return True

def GetPeriod(code):
    for period in range(1, len(code)):
        if HasPeriod(code, period):
            return period
    return len(code)

print(sum(map(GetPeriod, codes)))
print(GetPeriod(''.join(codes)))
