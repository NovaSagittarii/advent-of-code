import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

sections = "\n".join(lines).split("\n\n")

def solve(a):
    n = len(a)
    m = len(a[0])
    dist = [[-1 for _ in range(m)] for _ in range(n)]
    q = []
    for i in range(n):
        for j, c in enumerate(a[i]):
            if c == "S": q.append((i, j))
    depth = 0
    while q:
        nq = []
        for i, j in q:
            if dist[i][j] != -1: continue
            dist[i][j] = depth
            for di, dj in DIR:
                ni, nj = i + di, j + dj
                if a[ni][nj] != '#':
                    nq.append((ni, nj))
        q = nq
        depth += 1
        # print(q)
    # for x in dist: print(*x)
    ans = 0
    for i in range(n):
        for j, c in enumerate(a[i]):
            if c == "@": ans += dist[i][j]
    return ans

res = [solve(s.split()) for s in sections]
ans = 1
for x in res: ans *= x
print(ans)
