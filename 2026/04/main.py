import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

def solve(s):
    n = len(s)
    ok = False
    for k in range(1, n+1):
        ref = [set() for _ in range(k)]
        for i, x in enumerate(s):
            if x != "?":
                ref[i % k].add(x)
                if len(ref[i % k]) >= 2: break
        for r in ref:
            if len(r) >= 2: break
        else:
            return k
    else:
        raise ValueError()

ans_p1 = 0
for line in lines:
    ans_p1 += solve(line)

print(ans_p1)
print(solve("".join(lines)))
