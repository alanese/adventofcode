import datetime as dt
from collections import defaultdict, namedtuple
from enum import Enum

class Connected(Enum):
    YES = 1
    MAYBE = 2
    NO = 3

Point = namedtuple('Point', ['x', 'y'])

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

trace_costs: dict[str, int] = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, ".": 0, "#": 0}
def cost(grid: list[list[str]]) -> int:
    total_cost: int = 0
    for y, row in enumerate(grid):
        for x, val in enumerate(row):
            total_cost += (1 + y + 1000*x) * trace_costs[val]
    return total_cost

with open("input-09.txt") as f:
    data: list[str] = [line.strip() for line in f]

grid: list[list[str]] = [list(line) for line in data]
unknown: set[tuple[int, int]] = set()
for y, row in enumerate(grid):
    for x, char in enumerate(row):
        if char == ".":
            unknown.add((x,y))

added: set[tuple[int, int]] = {(-1, -1)} #dummy to ensure loop starts

while len(added) != 0:
    added = set()
    for x, y in unknown:
        val = deduce_value(x, y, grid)
        if val != ".":
            grid[y][x] = val
            added.add((x,y))
    unknown -= added

for row in grid:
    print(row)
print(cost(grid))