import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

a = lines
n = len(a)
m = len(a[0])

ans_p1 = 0
for i in range(n):
    jdx = [j for j, c in enumerate(a[i]) if c == '#']
    for j0 in jdx:
        for j1 in jdx:
            if j0 >= j1: continue
            w = j1 - j0
            ni = i + w
            if ni < n and a[ni][j0] == '#' and a[ni][j1] == '#':
                ans_p1 += 1
                # print(i, ni, j0, j1)
print(ans_p1)
