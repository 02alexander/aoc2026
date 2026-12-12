from typing import NamedTuple
import sys

lines = sys.stdin.readlines()

def part1(acc: int = 2026):
    for line in lines:
        parts = line.split()
        rh = parts[2:]

        if len(rh) > 3:
            cond = eval("".join(rh[4:]))
            if cond:
                acc = eval("".join(rh[:3]))
        else:
            acc = eval("".join(rh[:3]))
        # print(acc)
    print(acc)



class Interval(NamedTuple):
    start: float
    end: float
    cnt: int = 1
    
    def split(self, other: "Interval") -> list["Interval"]:        
        a, b = sorted([self, other])

        if a.end <= b.start:
            return [a, b]
        elif a.start <= b.start and b.end <= a.end:
            return remove_empty(
                [
                    Interval(a.start, b.start, a.cnt),
                    Interval(b.start, b.end, a.cnt + b.cnt),
                    Interval(b.end, a.end, a.cnt)
                ]
            )
        elif b.start < a.end and b.end > a.end:
            return remove_empty(
                [
                    Interval(a.start, b.start, a.cnt),
                    Interval(b.start, a.end, a.cnt + b.cnt),
                    Interval(a.end, b.end, b.cnt)
                ]
            )
        raise RuntimeError("Oh no")

    def intersection(self, other: "Interval") -> "Interval":
        a, b = sorted([self, other])
        if b.end <= a.end:
            return Interval(b.start, b.end, a.cnt + b.cnt)
        elif b.start <= a.end and b.end > a.end:
            return Interval(b.start, a.end, a.cnt + b.cnt)
        else:
            return Interval(b.start, b.start, 0)

    def contains(self, k: float) -> bool:
        return self.start <= k < self.end

    def overlaps(self, other: "Interval") -> bool:
        a, b = sorted([self, other])
        return a.contains(b.start)

    def perfect_fit(self, other: "Interval") -> bool:
        return self.start == other.start and self.end == other.end

    def transform(self, coeff: int, nb: int) -> "Interval":
        if coeff == 1:
            start = self.start*coeff+nb
            end = self.end*coeff+nb
            return Interval(start, end, self.cnt)
        elif coeff == -1:
            start = self.start*coeff+nb
            end = self.end*coeff+nb
            return Interval(end+1, start+1, self.cnt)
        else:
            raise RuntimeError("Invalid coeff")

    def len(self) -> float:
        return self.end - self.start
    
def remove_empty(l: list[Interval]) -> list[Interval]:
    return [i for i in l if i.len() > 0]

def apply_line(interval: Interval, coeff: int, nb: int, comp: str | None, comp_rh: int = 0) -> list[Interval]:

    if comp is None:
        return [interval.transform(coeff, nb)]
    elif comp == ">":
        affected_interval = Interval(comp_rh+1, float("inf"), 0)
        unaffected_interval = Interval(float("-inf"), comp_rh+1, 0)

        return [
            affected_interval.intersection(interval).transform(coeff, nb),
            unaffected_interval.intersection(interval)
        ]
    elif comp == "<":
        affected_interval = Interval(float("-inf"), comp_rh, 0)
        unaffected_interval = Interval(comp_rh, float("inf"), 0)
        return [
            affected_interval.intersection(interval).transform(coeff, nb),
            unaffected_interval.intersection(interval)
        ]

    raise RuntimeError("Oh no")

def part2():
    intervals = [Interval(float("-inf"), float("inf"), 1)]
    for k, line in enumerate(lines[:]):
        line = line.strip()
        print(line)
        parts = line.split()
        rh = parts[2:]

        nb = None
        coeff = 1
        if rh[0] == "acc":
            if rh[1] == "-":
                nb = -int(rh[2])
            else:
                nb = int(rh[2])
        else:
            if rh[1] == "-":
                coeff = -1
            nb = int(rh[0])

        comp = rh[5] if len(rh) > 3 else None
        comp_rh = int(rh[6]) if len(rh) > 3 else 0

        new_intervals = []

        for interval in intervals:
            # print(interval)
            out = remove_empty(apply_line(interval, coeff, nb, comp, comp_rh))
            new_intervals += out
            # print(out)
            # print()

        intervals = new_intervals
        intervals.sort()

        dedup_intervals = []
        i = 0
        while i < len(intervals):
            elem = intervals[i]
            k = elem.cnt
            i += 1
            j = i
            while j < len(intervals):
                other = intervals[j]
                if elem.perfect_fit(other):
                    print("Dedup!!")
                    print(elem, other)
                    j += 1
                    i += 1
                    k += other.cnt
                else:
                    break
            dedup_intervals.append(Interval(elem.start, elem.end, k))
        intervals = dedup_intervals

        print(k)
        print(intervals)
        print(len(intervals))
        print()

    sm = 0

    for interval in intervals:
        if interval.contains(2026):
            sm += interval.cnt
    print(sm)
    # print(len(vals))

part1()
part2()
