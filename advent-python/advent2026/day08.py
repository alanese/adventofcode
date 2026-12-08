import datetime as dt
import math

#Find the smallest window such that sum(1..window) >= n
#and difference between n and that sum
def get_window_position(n: int) -> tuple[int, int]:
    root: float = (-0.5 + math.sqrt(0.25 + 2*n))
    window: int = math.ceil(root)
    window_top: int = (window * (window+1)) // 2
    return window, window_top-n

#Find the element at index n of the password sequence seeded with start
def get_value(n: int, start: str, cache: dict[int, str] = {}) -> str:
    if n < len(start):
        return start[n]
    elif n in cache:
        return cache[n]

    window: int; offset: int
    window, offset = get_window_position(n - len(start)+1)

    cache[n] = get_value(window + offset-1 , start, cache)
    return cache[n]
    
start: dt.datetime = dt.datetime.now()
with open("input-08.txt") as f:
    lines: list[str] = [line.strip() for line in f]

seed: str = lines[0].split()[1]
start_pos: int = int(lines[1].split()[2])
pw_length: int = int(lines[2].split()[2])
setup: dt.datetime = dt.datetime.now()
cache: dict[int, str] = {}
res: str = ""
for i in range(start_pos, start_pos+pw_length):
    res += get_value(i-1, seed, cache)
print(f"Part 1: {res}")
p1: dt.datetime = dt.datetime.now()

res = ""
for i in range(start_pos+100000000000000, start_pos+100000000000000+pw_length):
    res += get_value(i-1, seed, cache)
print(f"Part 2: {res}")
end: dt.datetime = dt.datetime.now()

print()
print(f"Setup: {setup - start}")
print(f"Part 1: {p1 - setup}")
print(f"Part 2: {end - p1}")
print(f"Total: {end-start}")

