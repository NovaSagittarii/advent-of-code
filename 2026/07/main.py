import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

known: dict[str, tuple[int, int]] = {}
for _ in lines:
    for line in lines:
        x = line.split()
        u = x[0]
        if u in known: continue
        if x[2] == "at":
            known[u] = tuple(map(int, x[-1].split(",")))
        elif x[-2] == "from" and x[-1] in known:
            x0, y0 = known[x[-1]]
            dx, dy = tuple(map(int, x[2].split(",")))
            known[u] = (x0 + dx, y0 + dy,)
        elif x[2] == "between" and x[-1] in known and x[-3] in known:
            x0, y0 = known[x[-1]]
            x1, y1 = known[x[-3]]
            known[u] = ((x0 + x1) // 2, (y0 + y1) // 2,)
            assert (x0 + x1) % 2 == 0
            assert (y0 + y1) % 2 == 0
print(",".join(map(str, known["SHOVEL"])))
