from tabnanny import check


import sys

lines = [line.strip() for line in sys.stdin.readlines()]


rows = len(lines)
cols = len(lines[0])
print(f'{rows}x{cols}')


def p1(lines: list[str]):
    cnt = 0
    for r in range(1, rows):
        for c in range(1, cols):
            for d in range(1, min(r,c)+1):
                # print(r, c, d)
                chrs = [lines[r-d][c], lines[r-d][c-d], lines[r][c-d], lines[r][c]]
                # print(chrs)
                if all(ch == "#" for ch in chrs):
                    # print(r,c, d)
                    cnt += 1
    return cnt

def check_point(lines: list[str], p) -> bool:
    r = round(p.real)
    c = round(p.imag)
    if r < 0 or c < 0 or r >= len(lines) or c >= len(lines[0]):
        return False
    return lines[r][c] == "#"

def p2(lines: list [str]):
    cnt = 0

    for r in range(1, rows):
        print(f"{r=}")
        for c in range(1, cols):
            for ir in range(r+1):
                for ic in range(c):
                    if (r,c) == (ir, ic):
                        continue
                    x1 = r + 1j*c
                    x2 = ir + 1j*ic
                    x21 = x1 - x2
                    x3 = x21*1j + x2
                    x4 = x21*1j + x1
                    # if (r,c) == (3,4):
                    #     print(x1)
                    #     print(x2)
                    #     print(x3)
                    #     print(x4)
                    #     print()
                    passes = True
                    for x in [x1, x2, x3, x4]:
                        if not check_point(lines, x):
                            passes = False
                    if passes:
                        # print("Passes!")
                        # print(x1, x2, x3, x4)
                        cnt += 1

    return cnt


print(p1(lines))
print(p2(lines))
