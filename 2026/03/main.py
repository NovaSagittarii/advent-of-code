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

ans_p2 = 0
p = []
for i, row in enumerate(lines):
    for j, c in enumerate(row):
        if c == '#': p.append((i, j))
P = set(p)
# print(P)

for xy in p:
    for pxy in p:
        if xy == pxy: continue
        x0, y0 = xy
        x1, y1 = pxy
        dx = x1 - x0
        dy = y1 - y0
        x2, y2 = x0 + dy, y0 - dx
        x3, y3 = x1 + dy, y1 - dx
        # print(xy, pxy, (x2, y2), (x3, y3))
        if (x2, y2) in P and (x3, y3) in P:
            ans_p2 += 1
            # print([dx, dy], xy, pxy, (x2, y2), (x3, y3))
print(ans_p2 // 4)

"""
 01234
0.#...
1....#
2.....
3#....
4...#.
0 1 -> 1 4 (+1 +3) 
0 1 -> 3 0 (+3 -1)
"""