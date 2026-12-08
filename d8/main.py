
import sys
from functools import cache
from math import sqrt, ceil

lines = [line.strip() for line in sys.stdin.readlines()]

orig_seed = lines[0].split()[1]
olen = len(orig_seed)
pstart = int(lines[1].split()[2])-1
plen = int(lines[2].split()[2])
print(pstart, plen)


def part1():
    
    seed = str(orig_seed)
    N = 1
    sol = None
    while True:
        print(N, seed)
        if len(seed) >= plen + pstart:
            sol = seed[pstart:pstart+plen]
            break
        
        seed = seed + seed[N-1:2*N-1][::-1]
        N += 1
    return sol

@cache
def letter(k):

    if k < olen:
        return orig_seed[k]
    
    # len after N its
    # N*(N+1)/2 + olen
    # For it to have len k+1 =>
    # N*(N+1)/2 + olen = k+1
    # N*(N+1) = 2*(k - olen)
    # N**2 + N = 2*(k - olen)
    # (N + 1/2)**2 - 1/4 = 2*(k - olen)
    # N = -1/2 + sqrt(1/4 + 2*(k+1-olen))
    #
    
    upn = ceil(round(-1/2 + sqrt(1/4 + 2*(k+1-olen)), 10))

    end_idx = round(upn*(upn+1)/2 + olen - 1)
    start_idx = round((upn-1)*upn/2 + olen - 1)
    assert(start_idx <= k <= end_idx)
    d = end_idx - k
    return letter(upn-1 + d)

def part2():
    s = ""
    offset = 100000000000000
    # offset = 0
    for k in range(pstart+offset, offset+pstart+plen):
        s += letter(k)
    return s

print(part1())
print(part2())

