from collections import defaultdict
import datetime as dt

initial: dt.datetime = dt.datetime.now()

#Return (x,y) rotated 90 degrees CCW around (center_x, center_y)
def rotate(x: int, y: int, center_x: int = 0, center_y: int = 0) -> tuple[int, int]:
    dx: int = x - center_x
    dy: int = y - center_y
    return (-dy + center_x, dx + center_y)

#Return (x,y) reflected across the line y=axis
def flip(x: int, y: int, axis: int) -> tuple[int, int]:
    return (x, 2*axis - y)

#Return the corresponding dictionary key for the given value, or (-1, -1) if not found
def get_position(value: int, grid: dict[tuple[int, int], int]) -> tuple[int, int]:
    for k, v in grid.items():
        if v == value:
            return k
    return (-1, -1)
    
#Read data
with open("input-06.txt") as f:
    data: dict[int, list[int]] = {}
    for line in f:
        num, rest = line.split("-", maxsplit=1)
        data[int(num)] = [int(x) for x in rest.split(",")]

after_read: dt.datetime = dt.datetime.now()

#Parse connections
connections: dict[int, set[int]] = defaultdict(set)
for node, neighbors in data.items():
    for neighbor in neighbors:
        connections[node].add(neighbor)
        connections[neighbor].add(node)

after_parse: dt.datetime = dt.datetime.now()

#Part 1 
#find a set of coordinates for all points
size = int(len(connections)**(1/2))
corner: int = -1
for node, neighbor in connections.items():
    if len(neighbor) == 2:
        corner = node
        break

#set up NW corner of grid
adjacent: list[int] = list(connections[corner])
grid: dict[tuple[int, int], int] = defaultdict(lambda: -1)
grid[(0, 0)] = corner
grid[(1, 0)] = adjacent[0]
grid[(0, 1)] = adjacent[1]

#Fill out top row
for x in range(2, size):
    prev = grid[(x-1, 0)]
    prevprev = grid[(x-2, 0)]
    for neighbor in connections[prev]:
        if len(connections[neighbor]) <= 3 and neighbor != prevprev:
            grid[(x, 0)] = neighbor
            break

#Fill out left edge
for y in range(2, size):
    prev = grid[(0, y-1)]
    prevprev = grid[(0, y-2)]
    for neighbor in connections[prev]:
        if len(connections[neighbor]) <= 3 and neighbor != prevprev:
            grid[(0, y)] = neighbor
            break

#fill rest of grid
for x in range(1, size):
    for y in range(1, size):
        north_neighbor = grid[(x, y-1)]
        west_neighbor = grid[(x-1, y)]
        nw_neighbor = grid[(x-1, y-1)]
        for next in connections[north_neighbor]:
            if next in connections[west_neighbor] and next != nw_neighbor:
                grid[(x,y)] = next
                break

#find center
print(f"Part 1: {grid[(size//2, size//2)]}")
after_p1: dt.datetime = dt.datetime.now()

#Start of part 2
#Target positions for IDs 1, 2, 3
tx1: int = 47; ty1: int = 30
tx2: int = 29; ty2: int = 59
tx3: int = 56; ty3: int = 35

#Find ID 1
x1: int; y1: int
x1, y1 = get_position(1, grid)

#Shift grid so ID 1 is in the correct position
dx: int = tx1 - x1
dy: int = ty1 - y1
grid = {(x+dx, y+dy): val for (x,y), val in grid.items()}
target_grid: dict[tuple[int, int], int] = {}

#Check all possible rotations and reflections fixing ID 1 for positions of IDs 2 and 3
for rotations in range(4):
    for reflect in (False, True):
        if len(target_grid) != 0:
            break
        new_grid = grid
        for _ in range(rotations):
            new_grid = {rotate(x, y, tx1, ty1): val for (x,y), val in new_grid.items()}
        if reflect:
            new_grid = {flip(x, y, ty1): val for (x,y), val in new_grid.items()}
        if new_grid.get((tx2, ty2), -1) == 2 and new_grid.get((tx3, ty3), -1) == 3:
            target_grid = new_grid

print(f"Part 2: {get_position(2026, target_grid)}")
end: dt.datetime = dt.datetime.now()

print()
print(f"Read: {after_read - initial}")
print(f"Setup: {after_parse - after_read}")
print(f"Part 1: {after_p1 - after_parse}")
print(f"Part 2: {end - after_p1}")
print(f"Total: {end - initial}")