#!/usr/bin/env python3

import sys
from random import uniform

_, arg1 = sys.argv
n = int(arg1)
for _ in range(n):
    print(''.join('.#'[uniform(0, 1) < 0.5] for _ in range(n)))
