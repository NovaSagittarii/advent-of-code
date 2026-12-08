import sys
lines = [line.strip() for line in sys.stdin]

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

from z3 import Real, Solver, unsat
var = {v: [Real(v+"_x"), Real(v+"_y")] for v in V}
s = Solver()
for k, v in known.items():
    s.add(var[k][0] == v[0])
    s.add(var[k][1] == v[1])
for u, rel, v, t in relations:
    if rel == "rel":
        s.add(var[u][0] == var[v][0] + t[0])
        s.add(var[u][1] == var[v][1] + t[1])
    elif rel == "bet":
        s.add(var[u][0] * 2 == var[v][0] + var[t][0])
        s.add(var[u][1] * 2 == var[v][1] + var[t][1])
res = s.check()
assert res != unsat, "No solution, somehow"
m = s.model()
mval = {d.name(): m[d] for d in m.decls()}
for u in ("SHOVEL", "X"):
    print(",".join(map(str, (mval[f"{u}_x"], mval[f"{u}_y"]))))
