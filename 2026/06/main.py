import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

V = set()
edges = []
for line in lines:
    u, vs = line.split('-')
    u = int(u)
    vs = list(map(int, vs.split(',')))
    for v in vs:
        edges.append((u, v))
        V.add(v)
    V.add(u)
adj = [[] for _ in range(max(V)+1)]
for u, v in edges:
    adj[u].append(v)
    adj[v].append(u)
print("N=", len(V), "E=", len(edges))

n = len(V)
m = len(edges)
side = round(n ** .5)
tdist = ((side - 1) // 2) * 2
# print(side, tdist)
def dists(s, targetdist=tdist):
    q = [s]
    nq = []
    vis = set(q)
    for _ in range(targetdist):
        for u in q:
            for v in adj[u]:
                if v in vis: continue
                vis.add(v)
                nq.append(v)
        q, nq = nq, []
    return set(q)
# dists(4, tdist)
s1, s2, s3, s4 = [x for x in V if len(adj[x]) == 2]
print(list(dists(s1) & dists(s2) & dists(s3) & dists(s4))[0])

# uh uv coord ??
"""
11 20
10 22
12 20
"""
def dists(s):
    q = [s]
    nq = []
    dists = [-1 for _ in range(max(V)+1)]
    dists[s] = 0
    for _ in range(side*2+1):
        for u in q:
            for v in adj[u]:
                if dists[v] != -1: continue
                dists[v] = _ + 1
                nq.append(v)
        q, nq = nq, []
    return dists
if n <= 9:
    ans = 7
    D = [dists(i)[7] for i in (1, 2, 3)]
    C = [(11, 20), (10, 22), (12, 20)]
else:
    ans = 2026
    D = [dists(i)[2026] for i in (1, 2, 3)]
    C = [(47, 30), (29, 59), (56, 35)]

x = s3 # idk why it flips if i change it :sob
row = []
vis = set()
for _ in range(side):
    row.append(x)
    vis.add(x)
    x = min(set(adj[x]) - vis, key=lambda v: len(adj[v]))
A = [row]
for _ in range(side-1):
    nrow = []
    for u in row:
        for v in adj[u]:
            if v not in vis:
                nrow.append(v)
                vis.add(v)
    A.append(nrow)
    row = nrow
if n <= 9:
    for x in A: print(x)
remap = {}
for i, row in enumerate(A):
    for j, x in enumerate(row):
        remap[x] = (i, j)
print(A[0])

for ox in range(100):
    for oy in range(100):
        for di in (-1, 1):
            for dj in (-1, 1):
                for u, xy in enumerate(C):
                    x, y = remap[u+1]
                    nx = ox + x*di
                    ny = oy + y*dj
                    if nx != xy[0] or ny != xy[1]:
                        break
                else:
                    x, y = remap[ans]
                    nx = ox + x*di
                    ny = oy + y*dj
                    print(f"{nx},{ny}")
                for u, xy in enumerate(C):
                    x, y = remap[u+1]
                    ny = ox + x*di
                    nx = oy + y*dj
                    if nx != xy[0] or ny != xy[1]:
                        break
                else:
                    x, y = remap[ans]
                    nx = ox + x*di
                    ny = oy + y*dj
                    print(f"{nx},{ny}")
