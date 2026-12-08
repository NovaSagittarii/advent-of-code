import math
import re
import sys
lines = [line.strip() for line in sys.stdin]
arrayint = lambda arr: list(int(x) for x in arr)

# >v<^
SLOPE = list(">v<^")
DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

seed = lines[0].split()[-1]
pidx = int(lines[1].split()[-1])
plen = int(lines[2].split()[-1])

s = seed
i = 0
while len(s) < pidx + plen:
    s += s[i:i+i+1][::-1]
    i += 1
print(s[pidx-1:pidx-1+plen])

# im going to play for delta for fun lol
# nvm i dont wanna think
# i = 0
# w = len(seed)
# idx = [(0, w, 0, w)]
# while w < pidx + plen + 2:
#     idx 
# def dfs(x): 