from sqlite3 import connect
import sys
import itertools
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

class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1]*n

    def rep(self, vertex):
        if self.parent[vertex] == vertex:
            return vertex
        else:
            rep = self.rep(self.parent[vertex])
            self.parent[vertex] = rep
            return rep
        
    def union(self, v1, v2):
        rep_a = self.rep(v1)
        rep_b = self.rep(v2)
        if rep_a != rep_b:
            self.size[rep_b] = self.size[rep_a] + self.size[rep_b]
        self.parent[rep_a] = rep_b
    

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

def neighbours(cord: complex) -> list[complex]:
    return [cord+dr for dr in (1, -1, 1j, -1j) if cord+dr in connections]

def must_connect(cord,  dr: complex) -> bool:
    if cord+dr not in connections:
        return False
    return len(connections[cord+dr]) == 1 and -dr in directions(cord+dr)

def get_valid_joints(cord: complex, check_loops=True) -> list[str]:
    joints = connections[cord]
    for dr in (1, -1, 1j, -1j):
        if must_connect(cord, dr):
            joints = filter_direction(joints, dr)
            # assert(len(connections[cord]) > 0)
        elif not can_connect(cord, dr):
            joints = remove_direction(joints, dr)
            # assert(len(connections[cord]) > 0)
    # return joints

    if check_loops:
        nw_joints = []
        for jnt in joints:
            if not create_invalid_loop(cord, jnt):
                nw_joints.append(jnt)
        return nw_joints
    else:
        return joints


def fill_singular() -> bool:
    """
    Removes all possible joints that attempts to go into adjacent tiles that doesn't allow it
    May need to be run several times, returns True if something had to be changed.
    """
    change = False
    for cord in list(undetermined):
        if len(connections[cord])  == 1:
            undetermined.remove(cord)
            continue

        nw = get_valid_joints(cord)
        if set(nw) != set(connections[cord]):
            change = True
            connections[cord] = nw
            # update_dsu(cord)

    return change

def part1():
    while fill_singular():
        print(len(undetermined))
    print(print_time())

def loop_rep(cord: complex) -> int:
    return dsu.rep(cord_to_dsuid[cord])

def create_invalid_loop(cord: complex, jnt: str) -> bool:
    nbs = [cord+dr for dr in connectors[jnt] if cord+dr in connections]
    if len(nbs) <2 :
        return False  
    # return loop_rep(nbs[0]) == loop_rep(nbs[1])
    return loop_rep(nbs[0]) == loop_rep(nbs[1]) and dsu.size[loop_rep(nbs[0])] != end_loop_len

def update_dsu(cord: complex):
    joints = connections[cord]
    if len(joints) == 1:
        joint = joints[0]
        for dr in connectors[joint]:
            if len(connections[cord+dr]) == 1:
                dsu.union(cord_to_dsuid[cord+dr], cord_to_dsuid[cord])

def fill_pairs() -> bool:
    change = False
    for cord in list(undetermined):
        if len(connections[cord]) == 0:
            print_mp()
            print(cord)
            assert False

        if len(connections[cord]) == 1:
            undetermined.remove(cord)
            continue

        old_joints = connections[cord]
        valid_joints = []
        for jnt in old_joints:
            old_parent = list(dsu.parent)
            connections[cord] = [jnt]
            update_dsu(cord)
            valid = True

            for nb in neighbours(cord):
                if len(connections[nb]) == 1:
                    continue
                nw = get_valid_joints(nb)
                if len(nw) == 0:
                    valid = False
                    break
            dsu.parent = old_parent
            if valid:
                valid_joints.append(jnt)
        connections[cord] = old_joints

        if set(valid_joints) != set(old_joints):
            change = True
            connections[cord] = valid_joints
            update_dsu(cord)
    return change

def free_nbs(cord: complex) -> list[complex]:
    assert len(connections[cord]) == 1
    dirs = connectors[connections[cord][0]]
    return [ cord+dr for dr in dirs if len(connections[cord+dr]) > 1]


def is_valid(cord: complex, jnt: str, depth: int) -> bool:
    """Returns False iff its invalid. May give false positives"""
    # print(f"is_valid({cord}, {jnt}, {depth})")
    if jnt not in get_valid_joints(cord):
        return False
    if depth == 0:
        return True
    
    old_joints = connections[cord]
    old_parent = list(dsu.parent)
    old_size = list(dsu.size)
    connections[cord] = [jnt]
    update_dsu(cord)

    valid = False
    nbs = free_nbs(cord)
    if len(nbs) != 1:
        valid = True
    else:
        for nb_jnt in connections[nbs[0]]:
            if is_valid(nbs[0], nb_jnt, depth-1):
                valid = True
                break
    
    dsu.parent = old_parent
    dsu.size = old_size
    connections[cord] = old_joints

    return valid

def part2():
    depth = 0
    while True:

        change = False
        for cord in list(undetermined):
            if len(connections[cord])  == 1:
                undetermined.remove(cord)
                continue
            
            valid_joints = []
            old_joints = connections[cord]
            for jnt in connections[cord]:
                if is_valid(cord, jnt, depth):
                    valid_joints.append(jnt)
            
            if set(old_joints) != set(valid_joints):
                change = True
                connections[cord] = valid_joints
                update_dsu(cord)

        if depth > 4:
            break
        
        if not change:
            depth += 1
        else:
            depth = 0
        print(len(undetermined))

    print(print_time())

cl = list(connectors.keys())

connections = {}
cord_to_dsuid = {}
dsuid_cnt = itertools.count()

inp = [line.strip() for line in  sys.stdin.readlines()]
height = len(inp)
width = len(inp[0])

dsu = DSU(height*width)

for r, line in enumerate(inp):
    for c, ch in enumerate(line):
        cord = r + 1j*c

        if ch != "#":
            dsuid = next(dsuid_cnt)
            cord_to_dsuid[cord] = dsuid

        if ch == ".":
            connections[cord] = cl
        elif ch != "#":
            connections[cord] = [ch]

end_loop_len = len(connections.keys())
print({cord: dsu.rep(cord_to_dsuid[cord])  for cord in connections})


# print_mp()
for cord in connections:
    update_dsu(cord)

undetermined = set(connections.keys())

part1()
for cord in connections:
    update_dsu(cord)

print("============= part2")
part2()

assert(len(undetermined) == 1)
last = next(iter(undetermined))
connections[last] = list(connectors.keys())
connections[last] = get_valid_joints(last, False)
print(undetermined)
print(connections[next(iter(undetermined))])
update_dsu(last)
# print_mp()
print(print_time())
print(end_loop_len, dsu.size[loop_rep(0)])

