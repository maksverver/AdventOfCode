import sys

codes = [line.strip() for line in sys.stdin]

def HasPeriod(code, period):
    chars = [None]*period
    for i, ch in enumerate(code):
        if ch != '?':
            j = i % period
            if chars[j] is None:
                chars[j] = ch
            elif chars[j] != ch:
                return False
    return True

def GetPeriod(code):
    for period in range(1, len(code)):
        if HasPeriod(code, period):
            return period
    return len(code)

print(sum(map(GetPeriod, codes)))
print(GetPeriod(''.join(codes)))
