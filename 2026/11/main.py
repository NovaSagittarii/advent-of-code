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
