from itertools import combinations

#Checks whether (x1, y1) and (x2,y2) are the top-left and bottom-right corners of
#an orthogonal square with all corners in trees
def is_orthog_square(x1: int, y1: int, x2: int, y2: int, trees: set[tuple[int, int]]) -> bool:
    dx = x1 - x2
    dy = y1 - y2
    if abs(dx) == abs(dy) and dx * dy > 0:
        if (x1, y2) in trees and (x2, y1) in trees:
            return True
    return False

#Check whether (x1, y1) and (x2, y2) are opposite corners of a square with all corners in trees
def is_any_square(x1: int, y1: int, x2: int, y2: int, trees: set[tuple[int, int]]) -> bool:
    dx: float = (x2 - x1) / 2
    dy: float = (y2 - y1) / 2
    mx: float = (x1 + x2) / 2
    my: float = (y1 + y2) / 2

    x3: float = mx + dy
    y3: float = my - dx
    x4: float = mx - dy
    y4: float = my + dx

    return (x3, y3) in trees and (x4, y4) in trees


#Read and process
with open("input-03.txt") as f:
    data: list[str] = [line.strip() for line in f.readlines()]

trees: set[tuple[int, int]] = set()

for y, line in enumerate(data):
    for x, char in enumerate(line):
        if char == '#':
            trees.add((x,y))

#Part 1
square_count: int = 0
for ((x1, y1), (x2, y2)) in combinations(trees, 2):
    if is_orthog_square(x1, y1, x2, y2, trees):
        square_count += 1

print(square_count)

#Part 2
square_count = 0
for ((x1, y1), (x2, y2)) in combinations(trees, 2):
    if is_any_square(x1, y1, x2, y2, trees):
        square_count += 1

print(square_count//2)