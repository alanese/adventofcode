import datetime as dt
from sympy import Matrix #Feels like cheating, may rewrite the RREF myself eventually

#Parse a string like "9960,1387" into a pair of ints
def parse_pair(pair: str) -> tuple[int, int]:
    split_str = pair.split(",")
    return (int(split_str[0]), int(split_str[1]))


start: dt.datetime = dt.datetime.now()

with open("input-07.txt") as f:
    data: list[list[str]] = [line.split() for line in f]

read: dt.datetime = dt.datetime.now()

polys: list[dict[str, float]] = []
vars: set[str] = set()
for line in data:
    poly: dict[str, float] = {}
    vars.add(line[0])
    if line[2] == "at":
        x: int; y: int
        x,y = parse_pair(line[3])
        poly[line[0]] = 1
        poly["CONST_X"] = x
        poly["CONST_Y"] = y
    elif line[3] == "from":
        vars.add(line[4])
        dx: int; dy: int
        dx, dy = parse_pair(line[2])
        poly[line[0]] = 1
        poly[line[4]] = -1
        poly["CONST_X"] = dx
        poly["CONST_Y"] = dy
    elif line[2] == "between":
        vars.add(line[3])
        vars.add(line[5])
        poly[line[0]] = -2
        poly[line[3]] = 1
        poly[line[5]] = 1
    else:
        print(f"unexpected line: {line}")
    polys.append(poly)

var_list: list[str] = list(vars)

matrix_l: list[list[float]] = []
for poly in polys:
    new_row: list[float] = [poly.get(var, 0) for var in var_list] + [poly.get("CONST_X", 0), poly.get("CONST_Y", 0)]
    matrix_l.append(new_row)

matrix = Matrix(matrix_l)

setup: dt.datetime = dt.datetime.now()

solved, pivots = matrix.rref()

shovel_col: int = var_list.index("SHOVEL")
shovel_row: int = list(solved[:, shovel_col]).index(1)
print(solved[shovel_row, -2:])
x_col: int = var_list.index("X")
x_row: int = list(solved[:, x_col]).index(1)
print(solved[x_row, -2:])
end: dt.datetime = dt.datetime.now()

print(f"Read: {read - start}")
print(f"Setup: {setup - read}")
print(f"Solve: {end - setup}")
print(f"Total: {end - start}")