#!/usr/bin/env python3

import sys

_, arg1 = sys.argv
n = int(arg1)
row = '.'*n
for _ in range(n):
    print(row)
