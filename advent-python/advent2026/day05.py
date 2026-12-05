import datetime as dt

def handle_button(init_value: int, button: str) -> int:
    if button.isdigit():
        return init_value * 10 + int(button)
    elif button[0] == "*":
            return init_value * int(button[1:])
    elif button[0] == "/":
        return init_value // int(button[1:])
    elif button[1] == "-":
        return int(str(init_value).replace(button[0], button[3]))
    elif button == "oct":
        return int(f'{init_value:o}')
    elif button == "bksp":
        return init_value // 10
    else:
        raise ValueError("Invalid button")

def handle_limit_button(init_value: int, button: str) -> int:
    next: int = handle_button(init_value, button)
    if next > 9999:
        return init_value
    else:
        return next

presetup: dt.datetime = dt.datetime.now()
with open("input-05.txt") as f:
    data: list[str] = [command[1:-1] for command in f.read().split()]

#Part 1
start: dt.datetime = dt.datetime.now()
out_values: set[int] = {0}

for _ in range(3):
    next_values: set[int] = set()
    for i in out_values:
        for button in data:
            next_values.add(handle_button(i, button))
    out_values |= next_values

print(sum(out_values))
after_p1: dt.datetime = dt.datetime.now()

#Part 2
poss_values: set[int] = {0}

prev_size: int = -1
while len(poss_values) != prev_size:
    prev_size = len(poss_values)
    next_values: set[int] = set()
    for i in poss_values:
        for button in data:
            next_values.add(handle_limit_button(i, button))
    poss_values |= next_values

print(sum(poss_values))
end: dt.datetime = dt.datetime.now()

print(f"Parse: {start - presetup}")
print(f"Part 1: {after_p1 - start}")
print(f"Part 2: {end - after_p1}")