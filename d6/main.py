from turtle import position
import sys
from collections import defaultdict
from math import sqrt
from copy import deepcopy
import numpy as np

Graph = dict[int, list[int]]
conns_init: defaultdict[int, list[int]] = defaultdict(list)

for line in sys.stdin.readlines():
    line = line.strip()
    orig, rest = line.split("-")
    orig = int(orig)
    rest = [int(a) for a in rest.split(",")]

    conns_init[orig] += rest
    for elem in rest:
        conns_init[elem].append(orig)
conns_global = dict(conns_init)

width = round(sqrt(len(conns_global)))
print(f"{width=}")


def find_edges(conns) -> list[int]:
    edges = []
    for orig, nbs in conns.items():
        if len(nbs) <= 3:
            edges.append(orig)
    return edges


def remove_node(conns, node: int):
    if node not in conns:
        return
    del conns[node]
    for nbs in conns.values():
        if node in nbs:
            nbs.remove(node)


def remove_nodes(conns, nodes: list[int]) -> Graph:
    conns = deepcopy(conns)
    for node in nodes:
        remove_node(conns, node)
    return conns


def part1(conns):
    conns = deepcopy(conns)
    while len(conns) > 1:
        edges = find_edges(conns)
        conns = remove_nodes(conns, edges)
    print(list(conns)[0])


def edges(conns, nodes: list[int]):
    return [node for node in nodes if len(conns[node]) <= 3]


def edges_oriented(conns):
    corner = None
    for orig, nbs in conns.items():
        if len(nbs) == 2:
            corner = orig
            break
    assert corner is not None

    seq = [corner, edges(conns, conns[corner])[0]]
    while True:
        prev = seq[-2]
        cur = seq[-1]
        nbs_edges = [nb for nb in conns[cur] if len(conns[nb]) <= 3]
        nbs_edges.remove(prev)
        assert len(nbs_edges) == 1
        nxt = nbs_edges[0]

        if nxt == corner:
            break
        seq.append(nbs_edges[0])
    return seq


def inner_edge(
    conns: Graph, pos: dict[int, complex], outer_edge: list[int]
) -> list[int]:
    inner_edge = []
    for i in range(len(outer_edge)):
        prev = outer_edge[i - 1]
        cur = outer_edge[i]
        nxt = outer_edge[(i + 1) % len(outer_edge)]

        if len(conns[cur]) == 3:
            nbs = list(conns[cur])
            nbs.remove(prev)
            nbs.remove(nxt)
            inner_node = nbs[0]
            inner_edge.append(inner_node)

            direction = pos[cur] - pos[prev]
            inner_pos = pos[cur] + 1j * direction
            pos[inner_node] = inner_pos
    return inner_edge


def ctonp(x: complex) -> np.ndarray:
    return np.array([x.real, x.imag])


def extend(x: complex) -> np.ndarray:
    return np.array([x.real, x.imag, 1])


def validate_positions(conns: Graph, pos: dict[int, complex]):

    for node, nbs in conns.items():
        origin = pos[node]
        diffs = set()
        for nb in nbs:
            diff = pos[nb] - origin
            assert diff * diff.conjugate() == 1
            diffs.add(diff)
        assert len(diffs) == len(nbs)


def part2(conns):
    conns = deepcopy(conns)
    outer_edge = edges_oriented(conns)
    positions = {}

    direction = 1
    pos = 0
    for i in range(len(outer_edge)):
        cur = outer_edge[(i + 1) % len(outer_edge)]
        pos += direction
        if len(conns[cur]) == 2:
            direction = direction * 1j
        positions[cur] = pos

    reduced_graph = deepcopy(conns)
    outer_edge = edges_oriented(reduced_graph)
    while len(reduced_graph) > 0:
        e = inner_edge(reduced_graph, positions, outer_edge)
        reduced_graph = remove_nodes(reduced_graph, outer_edge)

        outer_edge = e

    validate_positions(conns, positions)

    origin_transformed = 47 + 30j
    origin = positions[1]

    transformed_pos = {
        # positions[1]: 47 + 30j,
        2: ctonp(29 + 59j - origin_transformed),
        3: ctonp(56 + 35j - origin_transformed),
    }

    # origin_transformed = 11 + 20j
    # origin = positions[1]

    # transformed_pos = {
    #     # positions[1]: 47 + 30j,
    #     2: ctonp(10 + 22j - origin_transformed),
    #     3: ctonp(12 + 20j - origin_transformed),
    # }

    # A@X = B
    B = np.stack(
        [
            transformed_pos[2],
            transformed_pos[3],
        ]
    ).T

    X = np.stack([ctonp(positions[2] - origin), ctonp(positions[3] - origin)]).T

    A = B @ np.linalg.inv(X)

    print(A @ ctonp(positions[7] - origin) + ctonp(origin_transformed))
    print(A @ ctonp(positions[2026] - origin) + ctonp(origin_transformed))


part1(conns_global)
part2(conns_global)
