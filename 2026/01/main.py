import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

a = map(int, lines)
cts = {}
for x in a:
    if x not in cts: cts[x] = 0
    cts[x] += 1
order = sorted(cts.keys(), key=lambda k: cts[k], reverse=True)
k1, k2, k3, *_ = order
print(k1 * k2 * k3)
k1, k2, k3, *_ = order[::-1]
print(k1 * k2 * k3)
