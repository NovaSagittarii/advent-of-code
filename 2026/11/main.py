import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

program = "\n".join([line + " else acc" if "if" in line else line for line in lines])

acc = 2026
exec(program)
print(acc)

def expr(s):
    m1 = re.match(r"acc = acc ([+-]) ([+-]?\d+)", s)
    m2 = re.match(r"acc = ([+-]?\d+) ([+-]) acc", s)
    if m1:
        # postacc = preacc + dx
        dx = (1 if m1.group(1) == "+" else -1) * int(m1.group(2))
        # return lambda x: x + dx
        # postacc - dx = preacc
        return lambda x: x - dx
    if m2:
        # postacc = dx + preacc
        dx = int(m2.group(1))
        invert = -1 if m2.group(2) == "-" else 0
        # return lambda x: dx + invert * x
        # postacc-dx = preacc
        # postacc = dx - preacc
        # preacc = dx - postacc
        dx = int(m2.group(1))
        invert = -1 if m2.group(2) == "-" else 1
        return lambda x: invert * (x - dx)

lo, hi = 2026, 2026
for line in reversed(lines):
    print((lo, hi), line)
    if "if" in line:
        e, cond = line.split(" if ")
        f = expr(e)
        _, ineq, ival = cond.split()
        ival = int(ival)
        plo, phi = f(lo), f(hi)
        cand = [lo, hi]
        if eval(f"{plo}{ineq}{ival}"): cand.append(plo)
        if eval(f"{phi}{ineq}{ival}"): cand.append(phi)
        lo, *_, hi = sorted(cand)
    else:
        f = expr(line)
        qlo, qhi = f(lo), f(hi)
        lo, hi = sorted([qlo, qhi])

class Interval:
    def __init__(self, l, r):
        self.l = l
        self.r = r
    def __repr__(self):
        return (self.l, self.r).__repr__()
    def norm(self):
        self.l, self.r = min(self.l, self.r), max(self.l, self.r)
    def apply(self, f):
        self.l = f(self.l)
        self.r = f(self.r)
        self.norm()
    def split(self, leq):
        if self.l == self.r:
            return (Interval(self.l, self.r), Interval(self.l, self.r))
        return (Interval(self.l, leq), Interval(leq+1, self.r))
    def valid(self):
        return self.l <= self.r

# ints = [Interval(400, 600)]
# for line in lines:
#     print(line)
#     if "if" in line:
#         e, cond = line.split(" if ")
#         f = expr(e)
#         _, ineq, val = cond.split()
#         val = int(val)
#         # x < val => x > val-1
#         if ineq == ">": val -= 1
#         nints = []
#         for i in ints:
#             # x < val => x <= val-1
#             splitted = i.split(val-1)
#             splitted[0 if ineq == "<" else 1].apply(f)
#             if i.l == i.r:
#                 splitted = [splitted[0 if ineq == "<" else 1]]
#             for s in splitted:
#                 if s.valid():
#                     nints.append(s)
#         print("nints", len(nints))
#         ints = nints
#         continue
#         ints.clear()
#         nints.sort(key=lambda x: (x.l, x.r))
#         lval, rval = nints[0].l, nints[0].r
#         for i in nints:
#             l, r = i.l, i.r
#             if l <= rval:
#                 rval = max(rval, r)
#             else:
#                 ints.append(Interval(lval, rval))
#                 lval, rval = l, r
#         else:
#             ints.append(Interval(lval, rval))
#         print(ints)
#     else:
#         f = expr(line)
#         for i in ints: i.apply(f)
#         print(len(ints))
# else:
#     # print(sum(i.r+1-i.l for i in ints))
#     print(sum(i.r<=2026<=i.l for i in ints))
