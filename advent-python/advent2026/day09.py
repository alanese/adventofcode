import datetime as dt
from enum import Enum

class Connected(Enum):
    YES = 1
    MAYBE = 2
    NO = 3

def print_grid(grid: list[list[str]]):
    for row in grid:
        print("".join(row))

#If possible, deduce the value of the cell (x,y) from the known elements of the grid
def deduce_value(x: int, y: int, grid: list[list[str]]) -> str:
    #Cells outside the area are effectively blocked; should never come up
    if x < 0 or y < 0 or x >= len(grid[0]) or y >= len(grid):
        return "#"
    north: str = "#" if y==0 else grid[y-1][x]
    south: str = "#" if y==len(grid)-1 else grid[y+1][x]
    west: str = "#" if x==0 else grid[y][x-1]
    east: str = "#" if x==len(grid[y])-1 else grid[y][x+1]

    north_status: Connected = Connected.YES if north in "F7|" else Connected.MAYBE if north == "." else Connected.NO
    south_status: Connected = Connected.YES if south in "JL|" else Connected.MAYBE if south == "." else Connected.NO
    west_status: Connected = Connected.YES if west in "FL-" else Connected.MAYBE if west == "." else Connected.NO
    east_status: Connected = Connected.YES if east in "J7-" else Connected.MAYBE if east == "." else Connected.NO

    no_count: int = sum([x == Connected.NO for x in (north_status, south_status, east_status, west_status)])
    if no_count > 2:
        return "#"
    elif (north_status == Connected.YES and east_status == Connected.YES) or (south_status == Connected.NO and west_status == Connected.NO):
        return "L"
    elif (north_status == Connected.YES and south_status == Connected.YES) or (east_status == Connected.NO and west_status == Connected.NO):
        return "|"
    elif (north_status == Connected.YES and west_status == Connected.YES) or (east_status == Connected.NO and south_status == Connected.NO):
        return "J"
    elif (east_status == Connected.YES and south_status == Connected.YES) or (north_status == Connected.NO and west_status == Connected.NO):
        return "F"
    elif (east_status == Connected.YES and west_status == Connected.YES) or (north_status == Connected.NO and south_status == Connected.NO):
        return "-"
    elif (south_status == Connected.YES and west_status == Connected.YES) or (north_status == Connected.NO and east_status == Connected.NO):
        return "7"
    else:
        return "."

def deduce_all(grid: list[list[str]]) -> list[list[str]]:
    new_grid: list[list[str]] = [list(row) for row in grid]

    unknown: set[tuple[int, int]] = set()
    for y, row in enumerate(new_grid):
        for x, val in enumerate(row):
            if val == ".":
                unknown.add((x,y))

    added: set[tuple[int, int]] = {(-1, -1)} #dummy to force loop to start
    while len(added) > 0:
        added = set()
        for x,y in unknown:
            val = deduce_value(x,y,new_grid)
            if val != ".":
                new_grid[y][x] = val
                added.add((x,y))
        unknown -= added
    return new_grid

def get_open_neighbors(x: int, y: int, grid: list[list[str]]) -> set[tuple[int, int]]:
    neighbors: set[tuple[int, int]] = set()
    if x > 0 and grid[y][x-1] == ".":
        neighbors.add((x-1,y))
    if x < len(grid[y])-1 and grid[y][x+1] == ".":
        neighbors.add((x+1,y))
    if y>0 and grid[y-1][x] == ".":
        neighbors.add((x,y-1))
    if y<len(grid)-1 and grid[y+1][x] == ".":
        neighbors.add((x,y+1))
    return neighbors

def deduce_from(grid: list[list[str]], points: set[tuple[int,int]]) -> list[list[str]]:
    new_grid: list[list[str]] = [list(row) for row in grid]

    while len(points) != 0:
        next_x:int; next_y:int
        next_x, next_y = points.pop()
        if new_grid[next_y][next_x] != ".":
            continue
        new_value: str = deduce_value(next_x, next_y, new_grid)
        if new_value != ".":
            new_grid[next_y][next_x] = new_value
            points |= get_open_neighbors(next_x, next_y, new_grid)

    return new_grid

def deduce_all_from(grid: list[list[str]]) -> list[list[str]]:
    open_spaces: set[tuple[int, int]] = set()
    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            if char == ".":
                open_spaces.add((x,y))
    return deduce_from(grid, open_spaces)


trace_costs: dict[str, int] = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, ".": 0, "#": 0}
def cost(grid: list[list[str]]) -> int:
    total_cost: int = 0
    for y, row in enumerate(grid):
        for x, val in enumerate(row):
            total_cost += (1 + y + 1000*x) * trace_costs[val]
    return total_cost

#Return all trace pieces that could fit at x,y given its neighbors
def legal_pieces(x: int, y: int, grid: list[list[str]]) -> list[str]:
    n_neighbor: str = "#" if y==0 else grid[y-1][x]
    s_neighbor: str = "#" if y==len(grid)-1 else grid[y+1][x]
    e_neighbor: str = "#" if x==len(grid[0])-1 else grid[y][x+1]
    w_neighbor: str = "#" if x==0 else grid[y][x-1]

    n_connect_must: bool = n_neighbor in "7F|"
    n_connect_ok: bool = n_connect_must or (n_neighbor == ".")
    s_connect_must: bool = s_neighbor in "JL|"
    s_connect_ok: bool = s_connect_must or (s_neighbor == ".")
    e_connect_must: bool = e_neighbor in "J7-"
    e_connect_ok: bool = e_connect_must or (e_neighbor == ".")
    w_connect_must: bool = w_neighbor in "FL-"
    w_connect_ok: bool = w_connect_must or (w_neighbor == ".")

    legal_pieces: list[str] = []
    if n_connect_ok and s_connect_ok and not (e_connect_must or w_connect_must):
        legal_pieces.append("|")
    if w_connect_ok and e_connect_ok and not (n_connect_must or s_connect_must):
        legal_pieces.append("-")
    if s_connect_ok and e_connect_ok and not (n_connect_must or w_connect_must):
        legal_pieces.append("F")
    if s_connect_ok and w_connect_ok and not (n_connect_must or e_connect_must):
        legal_pieces.append("7")
    if n_connect_ok and e_connect_ok and not (s_connect_must or w_connect_must):
        legal_pieces.append("L")
    if n_connect_ok and w_connect_ok and not (s_connect_must or e_connect_must):
        legal_pieces.append("J")

    return legal_pieces

#Find the coordinates of a "." in the grid, or None if none exist
def find_dot(grid: list[list[str]]) -> tuple[int,int] | None:
    for y, line in enumerate(grid):
        for x, char in enumerate(line):
            if char == ".":
                return (x,y)
    return None

def is_solved(grid: list[list[str]]) -> bool:
    blocked_count: int = 0
    start_x: int = -1
    start_y: int = -1
    for y, line in enumerate(grid):
        for x, char in enumerate(line):
            if char == ".":
                return False
            elif char == "#":
                blocked_count += 1
            elif start_x == -1:
                start_x, start_y = x,y

    unblocked_cells: int = len(grid) * len(grid[0]) - blocked_count

    checked: set[tuple[int, int]] = set()
    to_check: set[tuple[int, int]] = {(start_x, start_y)}
    while len(to_check) > 0:
        next_x: int; next_y: int
        next_x, next_y = to_check.pop()
        if (next_x, next_y) in checked:
            continue
        next_char = grid[next_y][next_x]
        if next_char in ".#":
            return False
        if next_char in "|LJ":
            to_check.add((next_x, next_y-1))
        if next_char in "|F7":
            to_check.add((next_x, next_y+1))
        if next_char in "-FL":
            to_check.add((next_x+1, next_y))
        if next_char in "-J7":
            to_check.add((next_x-1, next_y))
        checked.add((next_x, next_y))
    return len(checked) == unblocked_cells

def solve_grid(grid: list[list[str]]) -> tuple[list[list[str]], bool]:
    next_space: tuple[int,int] | None = find_dot(grid)
    if next_space is None:
        return grid, is_solved(grid)
    next_x: int; next_y:int
    next_x, next_y = next_space

    new_grid: list[list[str]] = [list(row) for row in grid]
    for next_piece in legal_pieces(next_x, next_y, grid):
        new_grid[next_y][next_x] = next_piece
        res_grid: list[list[str]] = deduce_from(new_grid, {(next_x, next_y)})
        res_grid: list[list[str]]; is_sol: bool
        res_grid, is_sol = solve_grid(new_grid)
        if is_sol:
            return res_grid, True
    return new_grid, False

start: dt.datetime = dt.datetime.now()
with open("input-09.txt") as f:
    data: list[str] = [line.strip() for line in f]

read: dt.datetime = dt.datetime.now()

grid: list[list[str]] = [list(line) for line in data]

p1_grid: list[list[str]] = deduce_all_from(grid)

print(f"Part 1: {cost(p1_grid)}")
p1_done: dt.datetime = dt.datetime.now()
#Part 2 start - danger, terrible (and possibly nonfunctional!) code ahead!
solved_grid: list[list[str]]; done: bool
solved_grid, done = solve_grid(grid)
print_grid(solved_grid)

p2_done:dt.datetime = dt.datetime.now()
print(f"Part 2: {cost(solved_grid)}")

print()
print(f"Read: {read - start}")
print(f"Part 1: {p1_done - read}")
print(f"Part 2: {p2_done - p1_done}")
print(f"Total: {p2_done - start}")