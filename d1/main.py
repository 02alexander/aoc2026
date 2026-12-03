#!/usr/bin/env python3

import sys
from collections import defaultdict
from math import prod

occs = defaultdict(int)

for line in sys.stdin.readlines():
    line = line.strip()
    if len(line) == 0:
        continue
    occs[int(line)] += 1

tpls = [(c, id) for id, c in occs.items()]
tpls.sort(reverse=True)
print(prod(id for _, id in tpls[:3] ))

tpls.sort(reverse=False)
print(prod(id for _, id in tpls[:3] ))