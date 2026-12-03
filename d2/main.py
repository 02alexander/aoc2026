
inp = list(input().strip())

colors = list('roygbv')

def p1(inp: list[str], colors: list[str]):
    tot = 0
    cur_col = colors.index('r')
    for c in inp:
        next_col = colors.index(c)
        if next_col == cur_col:
            tot += len(colors)
        else:
            tot += (next_col - cur_col) % len(colors)
        # print(c, )
        cur_col = next_col
    return tot

def p2(inp: list[str]):
    colors = list('oygbvr')
    sort_inp = sorted(inp, key=lambda x: -colors.index(x))
    return p1(sort_inp, colors=colors)

# print(p1(inp))
print(p2(inp))
# print(p2(list("vrvbvg")))
# print(p1("roygbv"))



