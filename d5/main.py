import sys
from enum import Enum

# lines = [line.strip() for line in sys.stdin.readlines()]


class Ops(Enum):
    Append = 1 # Appends rightmost?
    Mul = 2
    Div = 3
    Replace = 4
    Oct = 5
    Backspace = 6 # Remove rightmost

def to_base(a: int, base: int):
    s = ""
    while a > 0:
        s += str(a % base)
        a = a // base
    if len(s) == 0:
        return 0
    return int(s[::-1])


def perform_op(prev: int, button: tuple[Ops, None | int, None | int]) -> int:
    op, arg1, arg2 = button
    if op == Ops.Append:
        return int(str(prev) + str(arg1))
    if op == Ops.Mul:
        return prev*arg1
    if op == Ops.Div:
        return prev // arg1
    if op == Ops.Replace:
        s = str(prev)
        return int(s.replace(str(arg1), str(arg2)))
    if op == Ops.Oct:
        return to_base(prev, 8)
    if op == Ops.Backspace:
        if prev == 0:
            return 0
        s = str(prev)[:-1]
        if len(s) == 0:
            return 0
        return int(s)
    else:
        raise Exception("Invalid Op")
    
buttons: list[tuple[Ops, None | int, None | int]] = []

bts = input()
for button in bts.split():
    button = button[1:-1]
    if button[0].isdigit() and ">" not in button:
        buttons.append((
            Ops.Append,
            int(button),
            None
        ))
    elif button[0].isdigit() and ">" in button:
        arg1, arg2 = button.split("->")
        buttons.append((
            Ops.Replace,
            int(arg1),
            int(arg2),
        ))
    elif button[0] == "*":
        buttons.append((
            Ops.Mul,
            int(button[1:]),
            None
        ))
    elif button[0] == "/":
        buttons.append((
            Ops.Div,
            int(button[1:]),
            None
        ))
    elif button[0] == "o":
        buttons.append((
            Ops.Oct,
            None,
            None
        ))
    elif button[0] == "b":
        buttons.append((
            Ops.Backspace,
            None,
            None
        ))



def part1(its: int):
    cur_set = {0}
    for _ in range(its):
        new_set = set()
        for val in cur_set:
            for button in buttons:
                new_set.add(perform_op(val, button))
        cur_set = new_set
        print(cur_set)

    return sum(cur_set)

def part2():
    cur_set = {0}
    explored_states = set()
    while True:
        diff = cur_set.difference(explored_states)
        if len(diff) == 0:
            break
        for val in diff:
            for button in buttons:
                nxt = perform_op(val, button)
                if nxt < 10000:
                    cur_set.add(nxt)
            explored_states.add(val)
    return sum(cur_set)



# print(to_base(123, 8))
# print(perform_op(101, (Ops.Replace, 1, 8)))


print(part1(3))
print(part2())
# print(buttons)
