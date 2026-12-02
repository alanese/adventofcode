from collections import Counter

waypoints: dict[str, int] = {'r': 0,
                             'o': 1,
                             'y': 2,
                             'g': 3,
                             'b': 4,
                             'v': 5}

with open("input-02.txt") as f:
    program: str = f.read()

#Part 1
pos: int = 0
laps: int = 0
for move in program:
    if waypoints[move] <= pos:
        laps += 1
    pos = waypoints[move]

print(laps*len(waypoints) + pos)

#Part 2
instructions: Counter = Counter([waypoints[move] for move in program])

pos = 0
target: int = 0
laps = 0
while instructions.total() > 0:
    while instructions[target] > 0:
        if target <= pos:
            laps += 1
        pos = target
        instructions[target] -= 1
    target = (target - 1) % len(waypoints)
print(laps*len(waypoints) + pos)