import sys
from functools import cache
from collections import deque

DIRS = [
    1,
    -1,
    1j,
    -1j,
]

class Map:
    label: str
    width: int
    graph: dict[complex, list[tuple[complex, complex]]]
    recursive: dict[complex, str]
    mundane_free: set[complex]

    def __init__(self, block: str):
        parts = block.split("\n\n")
        self.label = parts[0][6]

        self.recursive = {}
        for r, line in enumerate(parts[1].splitlines()):
            for c, ch in enumerate(line):
                self.recursive[r + 1j * c] = ch

        self.mundane_free = set()
        for r, line in enumerate(parts[1].splitlines()):
            for c, ch in enumerate(line):
                if ch == ".":
                    self.mundane_free.add(r + 1j * c)
        self.width = len(parts[1].splitlines())

    def rec_str(self) -> str:
        out = ""
        for r in range(self.width):
            for c in range(self.width):
                out += self.recursive[r + 1j * c]
            if r != self.width - 1:
                out += "\n"
        return out

    def entrances(self) -> list[tuple[complex, complex]]:
        mid = (self.width - 1) / 2
        return [
            (mid, -1j),
            (1j * mid, -1),
            (mid + 1j * (self.width - 1), 1j),
            ((self.width - 1) + 1j * mid, 1),
        ]
    
    def dists_single(self, start: complex):
        visited = set()
        q = deque()
        q.append((0, start))
        while len(q) > 0:
            d, cur = q.popleft()

        pass

    def dists_mundane(self) -> dict[complex, list[tuple[complex, complex]]]:

        return {}


@cache
def dists(mp_name: str, expands: int) -> dict[complex, list[tuple[complex, complex]]]:
    mp = name_to_map[mp_name]
    if expands == 0:
        pass

    return {}


name_to_map = {}
for block in sys.stdin.read().split("\n\n\n"):
    mp = Map(block)
    name_to_map[mp.label] = mp

print(name_to_map["T"].rec_str())
