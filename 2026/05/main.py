import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

ops = [x[1:-1] for x in lines[0].split()]
print(ops)
# [9] [*9] [/2] [1->9] [oct] [bksp]

qq, q = ["0"], []
vis = set()
for x in range(3+1):
    while qq:
        x = qq.pop()
        if x in vis: continue
        vis.add(x)

        for op in ops:
            if op == "oct":
                q.append(oct(int(x))[2:])
            elif op == "bksp":
                nx = x[:-1]
                q.append("0" if nx == "" else nx)
            elif op[0] == "*":
                nx = str(int(x) * int(op[1:]))
                q.append(nx)
            elif op[0] == "/":
                nx = str(int(x) // int(op[1:]))
                q.append(nx)
            elif len(op) > 1 and op[1] == "-":
                print(op, "??")
                nx = x.replace(op[0], op[-1])
                print(x, nx, op[1], op[-1])
                q.append(nx)
            else:
                q.append(x + op)
    q, qq = qq, q
print(sum(set(map(int, vis))))
print(sorted(set(map(int, vis))))
