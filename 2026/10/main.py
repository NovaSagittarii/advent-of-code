import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list("RDLU")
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

print()
def solve2(a):
    n = len(a)
    m = len(a[0])
    vis = set()
    q = []
    for i in range(n):
        for j, c in enumerate(a[i]):
            if c == "@": q.append((i, j))
    q = [tuple(q)]
    depth = 0
    while q:
        print("\r", depth, len(q))
        nq = []
        for zij in q:
            for i, j in zij:
                if a[i][j] != 'S': break
            else:
                return depth
            for di, dj in DIR:
            # print(nq, "go", "RRRRDLLLLDDDDRRUURRDD"[depth])
            # for di, dj in [DIR[SLOPE.index("RRRRDLLLLDDDDRRUURRDD"[depth])]]:
                xij = tuple((i, j) if a[i+di][j+dj] == '#' else (i+di, j+dj) for i, j in zij)
                if xij in vis: continue
                vis.add(xij)
                nq.append(xij)
        # print(q, "nq->", nq)
        q = nq
        depth += 1
        # print(q)
    # for x in dist: print(*x)
    return -1

res2 = [solve2(s.split()) for s in sections]
ans2 = 1
print(res2)
for x in res2: ans2 *= x
print(ans2)
