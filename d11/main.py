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

def part2():
    vals = {2026}
    for k, line in enumerate(lines[::-1]):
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

        # print(line)
        # print(coeff, nb)
        valid_inp = set()

        def condition(rh: list[str], k: int) -> bool:
            if rh[5] == ">":
                return k > int(rh[6])
            else:
                return k < int(rh[6])

        # out = coeff*inp + nb
        for out in vals:

            if len(rh) > 3:
                inp = (out - nb)*coeff
                if not condition(rh, out):
                    valid_inp.add(out)
                if condition(rh, inp):
                    valid_inp.add(inp)
            else:
                valid_inp.add((out - nb)*coeff)
        vals = valid_inp
        print(k, len(vals))

    print(len(vals))

part1()
part2()
