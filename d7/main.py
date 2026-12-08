from enum import Enum
import sys
import numpy as np

class Op(Enum):
    Fixed = 3
    Relative = 1
    Between = 2

lines = [line.strip() for line in sys.stdin.readlines()]

positions = {}

symbols = set()

ops = []

for line in lines:
    name, _, op_str = line.split(" ", maxsplit=2)

    # print(name, op_str)
    symbols.add(name)
    if op_str.startswith("at"):
        s = op_str.split(maxsplit=1)[1]
        x, y = [int(p) for p in s.split(",")]
        # positions[name] = x + 1j*y
        ops.append([Op.Fixed, name, x + 1j*y])
    elif op_str.startswith("between"):
        _, arg1, _, arg2 = op_str.split()
        symbols.add(arg1)
        symbols.add(arg2)
        ops.append([Op.Between, name, arg1, arg2])
    else:
        rel_str, _, arg1 = op_str.split()
        symbols.add(arg1)
        x, y = [int(p) for p in rel_str.split(",")]
        ops.append([Op.Relative, name, x + 1j*y, arg1])

symbols = list(symbols)
n = len(symbols)
si = {
    name: 2*i for i, name in enumerate(symbols)
}

rows = len(ops)*2
A = np.zeros((rows, 2*n))
b = np.zeros((rows,))
for ri, op in enumerate(ops):
    opid = op[0]
    if opid == Op.Relative:
        name, rel_pos, origin = op[1:]
        A[2*ri, si[name]] = 1
        A[2*ri+1, si[name]+1] = 1
        A[2*ri, si[origin]] = -1
        A[2*ri+1, si[origin]+1] = -1
        b[2*ri] = rel_pos.real
        b[2*ri+1] = rel_pos.imag
    elif opid == Op.Between:
        name, point1, point2 = op[1:]
        A[2*ri, si[name]] = 2
        A[2*ri+1, si[name]+1] = 2
        A[2*ri, si[point1]] = -1
        A[2*ri+1, si[point1]+1] = -1
        A[2*ri, si[point2]] = -1
        A[2*ri+1, si[point2]+1] = -1
    elif opid == Op.Fixed:
        name, p = op[1:]
        A[2*ri, si[name]] = 1
        A[2*ri+1, si[name]+1] = 1
        b[2*ri] = p.real
        b[2*ri+1] = p.imag

print(b)
print(A.shape)
print(b.shape)
print("solving...")
sol, _, _, _ = np.linalg.lstsq(A, b)
# print(f'{round(sol[si["SHOVEL"]])},{round(sol[si["SHOVEL"]+1])}')
print(f'{round(sol[si["X"]])},{round(sol[si["X"]+1])}')
# print(np.linalg.solve(A, b)[si["SHOVEL"]])

print(len(symbols))


# print(ops)

# done = True
# while not done:
#     done = True
    
#     for i in range(len(ops)):
#         opid = ops[i][0]
#         print(opid)
#         if opid == Op.Relative:
#             name, rel_pos, origin = ops[i][1:]
#             if origin in positions:
#                 positions[name] = rel_pos + positions[origin]
#                 del ops[i]
#                 done = False
#                 break
#             elif name in positions:
#                 positions[origin] = -rel_pos + positions[name]
#                 del ops[i]
#                 done = False
#                 break
#         elif opid == Op.Between:
#             name, arg1, arg2 = ops[i][1:]
#             if arg1 in positions and arg2 in positions:
#                 positions[name] = (positions[arg1] + positions[arg2]) / 2
#                 del ops[i]
#                 done = False
#                 break
#             elif name in positions and arg1 in positions:
#                 positions[arg2] = 2*positions[name] - positions[arg1]
#                 del ops[i]
#                 done = False
#                 break
#             elif name in positions and arg2 in positions:
#                 positions[arg1] = 2*positions[name] - positions[arg2]
#                 del ops[i]
#                 done = False
#                 break



# print(positions)
# print(positions["SHOVEL"])

