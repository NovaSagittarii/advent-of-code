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

# s = seed
# i = 0
# while len(s) < pidx + plen:
#     s += s[i:i+i+1][::-1]
#     i += 1
# print(s[pidx-1:pidx-1+plen])

# im going to play for delta for fun lol
# nvm i dont wanna think
# huh i didn't think they'd just +1e14 on me like that...
# i did see that coming but i didn't see HOW that was coming... :pensive:
# i = 0
# w = len(seed)
# idx = [(0, w, 0, w)]
# while w < pidx + plen + 2:
#     idx 
# def dfs(x): 

def solve(seed, pidx, plen):
    pidx -= 1
    i = 0
    w = len(seed)
    idx = [(0, w, 0, w)]
    while w <= pidx + plen + 2:
        newstr = i + 1
        idx.append((w, w + newstr, i, i + newstr))
        w += newstr
        i += 1
    print(len(idx))
    def dfs(x):
        if x < len(seed): return seed[x]
        # too lazy to binarysearch, surely O(kn) is fast enough
        # nvm its not, man...
        lo, hi, lmid = 0, len(idx), 10**18
        while lo <= hi:
            mid = lo + (hi - lo) // 2  # unnecessary in py but makes me happy
            l, r, *_ = idx[mid]
            if x < r:
                lmid = mid
                hi = mid - 1
            else:
                lo = mid + 1
        l, r, gl, gr = idx[lmid]
        # print(x, l, r, gl, gr)
        return dfs(gl + r-1-x)

    return "".join(dfs(x) for x in range(pidx, pidx+plen))
print(solve(seed, pidx, plen))
pidx += 100000000000000
print(solve(seed, pidx, plen))
