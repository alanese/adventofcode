def one_instruction(code: str) -> bool:
    values: set[str] = set(code)
    return ("?" in values and len(values) <= 2) or (len(values) <= 1)

def working_length(code: str, length: int) -> bool:
    if len(code) <= length:
        return True
    for i in range(length):
        if not one_instruction(code[i::length]):
            return False
    return True

def shortest_instructions(code: str) -> int:
    for i in range(1,  len(code)+1):
        if working_length(code, i):
            return i
    return -1

with open("input-04.txt") as f:
    data: list[str] = [line.strip() for line in f]

#Part 1
print(sum([shortest_instructions(line) for line in data]))

#Part 2
long_data = ""
for line in data:
    long_data += line

print(shortest_instructions(long_data))