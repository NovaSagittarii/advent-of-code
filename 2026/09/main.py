import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

a = [list(line) for line in lines]
n = len(a)
m = len(a[0])

DR = 1
DD = 2
DL = 4
DU = 8
lt = {
    "F": DD | DR,
    "7": DD | DL,
    "L": DU | DR,
    "J": DU | DL,
    "|": DU | DD,
    "-": DL | DR,
}
cost = { "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13 }
assert len(set(lt.values())) == len(lt)
rlt = {v: k for k, v in lt.items()}
lt["."] = 15
lt["#"] = 0

dirs = {
    DR: (0, 1),
    DD: (1, 0),
    DL: (0, -1),
    DU: (-1, 0),
}
rdirs = {k: tuple(map(lambda x: x*-1, v)) for k, v in dirs.items()}
odirs = {DR: DL, DL: DR, DU: DD, DD: DU}

ok = False
while not ok:
    ok = True
    for i, row in enumerate(a):
        for j, c in enumerate(row):
            if c != '.': continue
            res = 0
            req = 0
            for d, dij in dirs.items():
                di, dj = dij
                ni, nj = i + di, j + dj
                if 0 <= ni < n and 0 <= nj < m and odirs[d] & lt[a[ni][nj]]:
                    res |= d
                    if a[ni][nj] != '.':
                        req |= d
            if req in rlt:
                a[i][j] = rlt[req]
                ok = False
            elif res in rlt:
                a[i][j] = rlt[res]
                ok = False
# for x in a: print(''.join(x))
ans_p1 = 0
for i, row in enumerate(a):
    for j, c in enumerate(row):
        ans_p1 += (1 + 1000*j + i) * cost.get(c, 0)
print(ans_p1)
