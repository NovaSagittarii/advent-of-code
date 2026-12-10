import heapq
from collections import deque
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

    vis = set()
    q = []
    for i in range(n):
        for j, c in enumerate(a[i]):
            if c == "@": q.append((i, j))
    k = len(q)
    print(n, m, k, ans)
    print("totstate", ((n-2)*(m-2))**k)
    # return (ans, 0)

    def cost(xij, d):
        # disable max for test case 1, 2, 5
        FACTOR = 1 if k >= 5 else 0
        return max(dist[i][j] for i, j in xij) * k//5*FACTOR  + sum(dist[i][j] for i, j in xij) + d * k
    q = [(cost(q, 0), 0, tuple(q))]
    while q:
        _cost, depth, zij = heapq.heappop(q)
        if len(q) & 0xfff == 0xfff: print(_cost, len(q), len(vis), end="\r")
        for i, j in zij:
            if a[i][j] != 'S': break
        else:
            return (ans, depth)
        for di, dj in DIR:
        # print(nq, "go", "RRRRDLLLLDDDDRRUURRDD"[depth])
        # for di, dj in [DIR[SLOPE.index("RRRRDLLLLDDDDRRUURRDD"[depth])]]:
            xij = tuple((i, j) if a[i+di][j+dj] == '#' else (i+di, j+dj) for i, j in zij)
            if xij in vis: continue
            vis.add(xij)
            heapq.heappush(q, (cost(xij, depth), depth+1, xij))

res = [solve(s.split()) for s in sections]
ans = 1
ans2 = 1
for x, y in res:
    ans *= x
    ans2 *= y
print([y for x, y in res])
print(ans)
print(ans2)
# [25, 25, 37, 79, 513]            +max//5 (iirc, maybe //4)
# [25, ?, ?, 79, 513] lower bound 0*max
