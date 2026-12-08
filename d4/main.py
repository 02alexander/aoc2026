import sys

def solve_size(line: str, rec_len: int) -> bool:
    rec = list("r"*rec_len)
    for i, ch in enumerate(line):
        if ch != "?":
            rec[i % len(rec)] = ch
    return check(line, rec)

def check(line: str, rec: list[str]) -> bool:
    for i, ch in enumerate(line):
        if ch != "?" and ch != rec[i % len(rec)]:
            return False
    return True

def solve(line: str) -> int:
    for rec_len in range(1, len(line)+1):
        if solve_size(line, rec_len):
            return rec_len
    assert(False)

lines = [line.strip() for line in sys.stdin.readlines()]


print(sum(solve(line) for line in lines))
print(solve(''.join(lines)))
