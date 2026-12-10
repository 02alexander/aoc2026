import sys
from collections import defaultdict, deque
from heapq import heapify, heappop, heappush

inp = sys.stdin.read()

DIRS = [
    1,
    -1,
    1j,
    -1j,
]


def shortest_path(
    free: set[complex], shelters: set[complex], start: complex
) -> tuple[int, complex]:

    visited = {start}
    horizon = [(0, start)]
    while len(horizon) > 0:
        d, cur = horizon.pop()
        if cur in shelters:
            return (d, cur)

        for diff in DIRS:
            nb = diff + cur
            if nb in free and nb not in visited:
                horizon.append((d + 1, nb))
                visited.add(nb)
    raise RuntimeError("Oh no")


def solve_reg(region: str):
    lines = region.splitlines()
    starts = []
    shelters = set()
    free = set()
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            cord = r + 1j * c
            if ch == "@" or ch == "." or ch == "S":
                free.add(cord)
            if ch == "S":
                shelters.add(cord)
            if ch == "@":
                starts.append(cord)

    return sum(shortest_path(free, shelters, start)[0] for start in starts)


def shortest_path_to(
    free: set[complex], end,
) -> dict[complex, int]:

    dist_to = {}
    horizon = deque([(0, end)])
    while len(horizon) > 0:
        d, cur = horizon.popleft()
        if cur in dist_to:
            continue
        dist_to[cur] = d

        for diff in DIRS:
            nb = diff + cur
            if nb in free and nb not in dist_to:
                horizon.append((d + 1, nb))

    return dist_to


def parse(inp: str) -> list[tuple[list[complex], list[complex], set[complex]]]:
    regions = []
    for region in inp.split("\n\n"):

        lines = region.splitlines()
        starts = []
        shelters = []
        free = set()
        for r, line in enumerate(lines):
            for c, ch in enumerate(line):
                cord = r + 1j * c
                if ch == "@" or ch == "." or ch == "S":
                    free.add(cord)
                if ch == "S":
                    shelters.append(cord)
                if ch == "@":
                    starts.append(cord)

        # l = []
        # for i in range(len(starts)):
        #     l.append((
        #         starts[i],
        #         shelters[i],
        #         free,
        #     ))
        regions.append((
            starts,
            shelters,
            free
        ))

    return regions

def part1(regions: list[tuple[list[complex], list[complex], set[complex]]]):

    prd = 1
    for (starts, ends, free) in regions:
        sm = 0
        for (start, end) in zip(starts, ends):
            dist_to = shortest_path_to(free, end)
            sm += dist_to[start]
        prd = prd * sm
    print(prd)

def solve_simul(free: set[complex], startsl: list[complex], endsl: list[complex]):
    assert(len(startsl) == len(endsl))
    ends = tuple(endsl)
    dists = [  shortest_path_to(free, end) for end in ends]
    def lower_bound(state: tuple[complex]):
        return max(dists[i][state[i]] for i in range(len(state)))

    starts: tuple[complex] = tuple(startsl) # ty: ignore
    visited = {starts}
    ident = 0
    horizon = [(ident, 0, starts)]

    while len(horizon) > 0:
        _, d, cur = heappop(horizon)

        for diff in DIRS:
            nb = []
            for i in range(len(cur)):
                if cur[i] + diff in free:
                    nb.append(cur[i] + diff)
                else:
                    nb.append(cur[i])
            nb: tuple[complex] = tuple(nb) #  ty: ignore
            if nb not in visited:
                heappush(horizon, (ident, d + 1, nb))
                ident += 1
                visited.add(nb)

                if nb == ends:
                    return d+1

def solve_simul_heur(free: set[complex], startsl: list[complex], endsl: list[complex]):
    assert(len(startsl) == len(endsl))
    ends = tuple(endsl)
    dists = [  shortest_path_to(free, end) for end in ends]
    def lower_bound(state: tuple[complex]):
        return max(dists[i][state[i]] for i in range(len(state)))

    starts: tuple[complex] = tuple(startsl) # ty: ignore
    visited = {starts}
    ident = 0
    horizon = [(lower_bound(starts), ident, 0, starts)]
    # horizon = [(ident, 0, starts)]

    while len(horizon) > 0:
        _, _, d, cur = heappop(horizon)
        # _, d, cur = heappop(horizon)

        for diff in DIRS:
            nb = []
            for i in range(len(cur)):
                if cur[i] + diff in free:
                    nb.append(cur[i] + diff)
                else:
                    nb.append(cur[i])
            nb: tuple[complex] = tuple(nb) #  ty: ignore
            if nb not in visited:
                heappush(horizon, (lower_bound(nb)+d+1, ident, d + 1, nb))
                # heappush(horizon, (ident, d + 1, nb))
                ident += 1
                # if ident % 100000 == 0:
                #     print("#nodes = ", ident)
                visited.add(nb)

                if nb == ends:
                    return d+1

def part2(regions: list[tuple[list[complex], list[complex], set[complex]]]):
    prd = 1
    # 628454400
    for (starts, ends, free) in regions[:-1]:
        print("max nodes = ", (len(free)/len(starts))**len(starts)  )
        a = solve_simul_heur(free, starts, ends)
        print("sol = ", a)
        prd = prd*a

    starts, ends, free = regions[-1]
    prd = prd*solve_simul(free, starts, ends)

    # prd = prd*495
    # When using 
    # sol =  495

    print(prd)

    # 628454400


regions = parse(inp)
part1(regions)
part2(regions)
