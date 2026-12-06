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
