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

# bro idk man
# from z3 import Int, Solver, unsat
# X = {}
# s = Solver()
# for i in range(n-1):
#     for j in range(m-1):
#         i = 2*i + 1
#         j = 2*j + 1
#         X[(i, j)] = Int(f"x_{i}_{j}")
#         s.add(0 <= X[(i, j)])
#         s.add(X[(i, j)] <= 1)
# # on a: (i, j) -> (2i, 2j)
# # for gaps, there will be at (2i+1, 2j+1)
# for i in range(n):
#     for j, c in enumerate(a[i]):
#         i, j = i * 2, j * 2
#         ws = [(i + di, j + dj) for di, dj in dirs.values()]
#         tot = sum(X[w] for w in ws if w in X)
#         s.add(tot == (2 if c != '#' else 0))
# nvm this doesn't work cuz you need all loops (idk how to join loops)

vis = [[0 for _ in range(m*2-1)] for _ in range(n*2-1)]
for x in a: print("".join(x))
for i in range(n):
    for j, c in enumerate(a[i]):
        if c == '#':
            for di, dj in dirs.values():
                # vis[2*i][2*j] = 3
                vis[2*i][2*j] = 3
                if 0 <= 2*i+di < n*2-1 and 0 <= 2*j+dj < m*2-1:
                    vis[2*i+di][2*j+dj] = 3
        elif c != '.':
            for d, dij in dirs.items():
                di, dj = dij
                # vis[2*i][2*j] = c
                if not d & lt[c]:
                    if 0 <= 2*i+di < n*2-1 and 0 <= 2*j+dj < m*2-1:
                        vis[2*i+di][2*j+dj] = 1
# for x in vis: print(*x)

maxdepth = n*m - sum(sum(1 for x in row if x == '#') for row in a)
depth = 0
si, sj = (0, 2)
assert a[si][sj] != '#'
assert not vis[si][sj]
sys.setrecursionlimit(n*m*2)
def dfs(i, j):
    global depth
    if depth == maxdepth and si == i and sj == j:
        for i in range(n):
            for j in range(m):
                if a[i][j] != '.': continue
                xi, xj = i * 2, j * 2
                nij = [(d, xi + dij[0], xj + dij[1]) for d, dij in dirs.items()]
                tot = sum(d for d, ni, nj in nij if 0 <= ni < n*2-1 and 0 <= nj < m*2-1 and vis[ni][nj] == 9)
                a[i][j] = rlt[tot]
        for x in a: print("".join(x))
        ans_p2 = 0
        for i, row in enumerate(a):
            for j, c in enumerate(row):
                ans_p2 += (1 + 1000*j + i) * cost.get(c, 0)
        print(ans_p2)

        depth = -999
    if vis[i][j]: return
    vis[i][j] = 1
    for d, dij in dirs.items():
        di, dj = dij
        ni, nj = i + di, j + dj
        if 0 <= ni < 2*n-1 and 0 <= nj < 2*m-1 and not vis[ni][nj]:
            vis[ni][nj] = 9
            depth += 1
            dfs(ni + di, nj + dj)
            depth -= 1
            vis[ni][nj] = 0
    vis[i][j] = 0
dfs(si, sj)
