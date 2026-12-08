import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

# oh there's duplicates...
# f = list(map(lambda x:x.split()[0], lines))
# print(len(f), len(set(f)))
# nvm turns out to be additional constraints

known: dict[str, tuple[int, int]] = {}
relations = []
V = []
for line in lines:
    x = line.split()
    u = x[0]
    if x[2] == "at":
        known[u] = tuple(map(int, x[-1].split(",")))
        V.append(u)
    elif x[-2] == "from":
        v = x[-1]
        D = tuple(map(int, x[2].split(",")))
        relations.append((u, "rel", v, D))
        V.extend((u, v))
    elif x[2] == "between":
        s = x[-1]
        t = x[-3]
        relations.append((u, "bet", s, t))
        V.extend((u, s, t))
V = set(V)
# formula = []
# relation = {}
# relations = []
# for line in lines:
#     x = line.split()
#     u = x[0]
#     # if u in known: continue
#     if x[2] == "at":
#         known[u] = tuple(map(int, x[-1].split(",")))
#     elif x[-2] == "from":
#         v = x[-1]
#         assert v != u
#         # ohhh it can be 2 sided...
#         # if x[-1] in known:
#         #     x0, y0 = known[x[-1]]
#         #     dx, dy = tuple(map(int, x[2].split(",")))
#         #     known[u] = (x0 + dx, y0 + dy,)
#         D = tuple(map(int, x[2].split(",")))
#         formula.append((u, [1, v], [1, D]))
#         formula.append((v, [1, u], [-1, D]))
#         relation[u] = ("rel", v, D)
#         relations.append((u, "rel", v, D))
#     elif x[2] == "between":
#         s = x[-1]
#         t = x[-3]
#         # s u t
#         formula.append((u, [0.5, s], [0.5, t]))
#         formula.append((s, [2, u], [-1, t])) # u - (t - u) = 2u-t
#         formula.append((t, [2, u], [-1, s])) # u - (s - u) = 2u-s
#         relation[u] = ("bet", s, t)
#         relations.append((u, "bet", s, t))

# def dfs(u):
#     if u in known: return known[u]
#     R = relation[u]
#     if R[0] == "rel":
#         x, y = dfs(R[1])
#         x += R[2][0]
#         y += R[2][1]
#         known[u] = (x, y)
#     elif R[0] == "bet":
#         x, y = dfs(R[1])
#         x2, y2 = dfs(R[2])
#         known[u] = ((x + x2) // 2, (y + y2) // 2)
#     return known[u]
# dfs("SHOVEL")
# dfs("X")

# why doesn't this work?
# while True:  # bfs ?
#     k0 = len(known)
#     for u, *rest in formula:
#         if u in known: continue
#         for k, v in rest:
#             if type(v) == str and v not in known: break
#         else:
#             X = [0, 0]
#             for k, v in rest:
#                 if type(v) == str:
#                     v = known[v]
#                 X[0] += v[0] * k
#                 X[1] += v[1] * k
#             known[u] = tuple(map(round, X))
#     if len(known) == k0: break
#     # print(len(V - set(known.keys())))
# 
# missing = V - set(known.keys())
# print("missing", len(missing), "X" in missing)
# print(",".join(map(str, known["SHOVEL"])))
# print(",".join(map(str, known["X"])))

# x0 = min(map(lambda x: x[0], known.values()))
# y0 = min(map(lambda x: x[1], known.values()))
# for k in known:
#     x, y = known[k]
#     known[k] = (x - x0, y - y0)
# for k, v in known.items():
#     x, y = v
#     print(f"point({x}, {y});")
# print()
# for line in lines:
#     x = line.split()
#     if x[2] == "between" and x[-1] in known and x[-3] in known:
#         x0, y0 = known[x[-1]]
#         x1, y1 = known[x[-3]]
#         print(f"line({x0}, {y0}, {x1}, {y1});")

"""
ok i think
a --- ? --- ?
|           |
?           ?
|           |
b --- ? --- c
is possible and it looks like you are underconstrained
but a,b,c + constraints are enough to know everything else...
"""

# somehow it is overconstrained
# del known["VK"]
# del known["VWVRM"]
# del known["NP"]
# del known["WRNNC"]
# del known["HF"]
adj = {v: [] for v in V}
reachable = set()
for u, rel, v, t in relations:
    if rel == "rel":
        adj[u].append(v)
        adj[v].append(u)
    else:
        adj[u].append(v)
        adj[v].append(u)
        adj[t].append(v)
        adj[v].append(t)
        adj[u].append(t)
        adj[t].append(u)
def dfs(u):
    if u not in adj: return
    if u in reachable: return
    reachable.add(u)
    for v in adj[u]: dfs(v)
dfs("SHOVEL")
dfs("X")

from z3 import Real as Int, Solver, unsat
var = {v: [Int(v+"_x"), Int(v+"_y")] for v in V}
s = Solver()
s.set(unsat_core=True)
for k, v in known.items():
    if k not in reachable: continue
    s.assert_and_track(var[k][0] == v[0], f"{k}.x = {v[0]}")
    s.assert_and_track(var[k][1] == v[1], f"{k}.y = {v[1]}")
for u, rel, v, t in relations:
    # print(u, rel, v, t)
    if u not in reachable: continue
    if rel == "rel":
        if v not in reachable: continue
        s.assert_and_track(var[u][0] == var[v][0] + t[0], f"{u}.x = {v}.x + {t[0]}")
        s.assert_and_track(var[u][1] == var[v][1] + t[1], f"{u}.y = {v}.y + {t[1]}")
    elif rel == "bet":
        if v not in reachable: continue
        if t not in reachable: continue
        s.assert_and_track(var[u][0] * 2 == var[v][0] + var[t][0], f"2 * {u}.x = {v}.x + {t}.x")
        s.assert_and_track(var[u][1] * 2 == var[v][1] + var[t][1], f"2 * {u}.y = {v}.y + {t}.y")
res = s.check()
print(res)
if res == unsat:
    print(s.unsat_core())
# print(s.statistics())
m = s.model()
mval = {d.name(): m[d] for d in m.decls()}
for u in ("SHOVEL", "X"):
    print(",".join(map(str, (mval[f"{u}_x"], mval[f"{u}_y"]))))
