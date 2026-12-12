from numpy import rec
import sys
from functools import cache
from collections import deque

DIRS = [
    1,
    -1,
    1j,
    -1j,
]

WIDTH = 0

name_to_recursive = {}
name_to_mundane = {}

for block in sys.stdin.read().split("\n\n\n"):
    parts = block.split("\n\n")
    name = parts[0][6]

    recursive = {}
    for r, line in enumerate(parts[1].splitlines()):
        for c, ch in enumerate(line):
            recursive[r + 1j * c] = ch
    name_to_recursive[name] = recursive 

    mundane_free = set()
    for r, line in enumerate(parts[2].splitlines()):
        for c, ch in enumerate(line):
            if ch == ".":
                mundane_free.add(r + 1j * c)
    name_to_mundane[name] = mundane_free

    width = len(parts[1].splitlines())
    WIDTH = width

HW = (WIDTH - 1) // 2

def solve_mundane(map_label: str, start_dr: complex) -> dict[complex, int]:
    mundane = name_to_mundane[map_label]
    diff = HW 
    mid = (1 + 1j)*HW

    dir_to_p = {
        dr: dr*diff + mid 
        for dr in DIRS
    }

    dist_to = {}
    q = deque()
    start = start_dr*diff + mid
    q.append((0, start ))
    while len(q) > 0:
        d, cur = q.popleft()
        if cur in dist_to:
            continue
        dist_to[cur] = d
        for dr in DIRS:
            if cur + dr in mundane:
                q.append((d+1, cur + dr))

    out = {}
    for dr, exit in dir_to_p.items():
        if exit != start and exit in dist_to:
            out[dr] = dist_to[exit]
    return out

@cache
def dists_single(mp_name: str, start_dr, expands: int) -> dict[complex, int]:
    recursive = name_to_recursive[mp_name]
    diff = HW 
    mid = (1 + 1j)*HW

    dist_to = {}
    q = deque()
    start = (start_dr, start_dr*diff + mid)
    q.append((0, start))
    while len(q) > 0:
        d, cur = q.popleft()
        if cur in dist_to:
            continue
        dist_to[cur] = d
        cur_dr, cur_p = cur

        dists_all = dists(recursive[cur_p] ,expands-1)

        for exit_dr, dist in dists_all[cur_dr].items():
            if cur_p + exit_dr in recursive:
                q.append((dist + d + 1, (-exit_dr, cur_p + exit_dr)))
        
    out = {}
    for exit_dr in DIRS:
        exit_p = exit_dr*diff + mid
        
        mn = float("inf")
        dists_entrances =dists(recursive[exit_p], expands-1)
        for dr, d in dists_entrances[exit_dr].items():
            if (dr, exit_p) in dist_to:
                mn = min(mn, d + dist_to[(dr, exit_p)])
        if mn != float("inf"):
            out[exit_dr] = mn
    return out

@cache
def dists(mp_name: str, expands: int) -> dict[complex, dict[complex, int]]:
    if expands == 0:
        out = {}
        for dr in DIRS:
            out[dr] = solve_mundane(mp_name, dr)
    else:
        out = {}
        for dr in DIRS:
            out[dr] = dists_single(mp_name, dr, expands)
    return out

print(solve_mundane("T", -1))
print(WIDTH)

print(dists("T", 9)[-1j][1j])
