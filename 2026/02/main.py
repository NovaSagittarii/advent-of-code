import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

base = "roygbv"
pattern = lines[0]
ans_p1 = 0
for c in pattern:
    ans_p1 += 1
    while base[ans_p1 % len(base)] != c:
        ans_p1 += 1
print(ans_p1)

priority = base[0] + base[1:][::-1]
print(pattern, priority)
pattern = "".join(sorted(list(pattern), key=lambda c: priority.index(c)))
ans_p2 = 0
for c in pattern:
    ans_p2 += 1
    while base[ans_p2 % len(base)] != c:
        ans_p2 += 1
print(ans_p2)
