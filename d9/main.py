from sqlite3 import connect
import sys
from itertools import product, chain
from copy import copy

def flatten(list_of_lists):
    "Flatten one level of nesting."
    return chain.from_iterable(list_of_lists)


connectors = {
    "|": (-1, 1),
    "-": (-1j, 1j),
    "F": (1, 1j),
    "7": (1, -1j),
    "L": (-1, 1j),
    "J": (-1, -1j),
}
ctot = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

cl = list(connectors.keys())

connections = {}

def directions(cord: complex) -> set[complex]:
    if cord not in connections:
        return set()
    return set(flatten(connectors[conn] for conn in connections[cord]))

def remove_direction(conns: list[str], dr) -> list[str]:

    out = copy(conns)
    i = 0
    while i < len(out):
        if dr in connectors[out[i]]:
            del out[i]
        else:
            i += 1
    return out
    
    return [conn for conn in conns if dr not in connectors[conn]]

def filter_direction(conns: list[str], dr) -> list[str]:
    return [conn for conn in conns if dr in connectors[conn]]

def can_connect(pos, dr) -> bool:
    if pos + dr not in connections:
        return False
    else:
        return -dr in directions(pos+dr)

inp = [line.strip() for line in  sys.stdin.readlines()]
height = len(inp)
width = len(inp[0])
for r, line in enumerate(inp):
    for c, ch in enumerate(line):
        cord = r + 1j*c
        if ch == ".":
            connections[cord] = cl
        elif ch != "#":
            connections[cord] = [ch]

def print_mp():
    for r in range(height):
        for c in range(width):
            cord = r + 1j*c
            if cord not in connections:
                print("#", end="")
            elif len(connections[cord]) == 1:
                print(connections[cord][0], end="")
            else:
                print(".", end="")

        print()

def print_time() -> int:
    sm = 0
    for r in range(height):
        for c in range(width):
            pos_factor = 1 + r + c * 1000
            cord = r + 1j*c
            if cord in connections and len(connections[cord]) == 1:
                sm += pos_factor*ctot[connections[cord][0]]
    return sm

def must_connect(cord,  dr: complex) -> bool:
    if cord+dr not in connections:
        return False
    return len(connections[cord+dr]) == 1 and -dr in directions(cord+dr)

print(connections)
print(directions(1j))

def main():

    change = True
    while change:
    # for _ in range(1):
        change = False
        for cord in list(connections.keys()):
            for dr in (1, -1, 1j, -1j):

                if must_connect(cord, dr):
                    nw =  filter_direction(connections[cord], dr)
                    print(f"filter {dr}, {connections[cord]} -> {nw}")
                    change = set(connections[cord]) != set(nw) or change
                    connections[cord] = nw
                    assert(len(connections[cord]) > 0)
                elif not can_connect(cord, dr):
                    nw = remove_direction(connections[cord], dr)
                    print(f"remove {dr}, {connections[cord]} -> {nw}")
                    change = set(connections[cord]) != set(nw) or change
                    connections[cord] = nw
                    assert(len(connections[cord]) > 0)

    print(connections[1+1j])
    print_mp()
    print(print_time())


    # print(connections[5])

main()