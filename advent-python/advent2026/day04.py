import datetime as dt

#Check whether code can be recreated with a single instruction
#by checking that all non-"?" characters are identical
def one_instruction(code: str) -> bool:
    ok_value: str|None = None
    for char in code:
        if char == "?":
            continue
        elif ok_value is None:
            ok_value = char
        elif char != ok_value:
            return False
    return True

#Determine whether an instruction set of length length
#can produce code
def working_length(code: str, length: int) -> bool:
    if len(code) <= length:
        return True
    for i in range(length):
        if not one_instruction(code[i::length]):
            return False
    return True

#Find the shortest instruction set that can produce code
def shortest_instructions(code: str) -> int:
    for i in range(1,  len(code)+1):
        if working_length(code, i):
            return i
    return -1 #This should never happen

before_open = dt.datetime.now()

with open("input-04.txt") as f:
    data: list[str] = [line.strip() for line in f]

start = dt.datetime.now()
#Part 1
print(sum([shortest_instructions(line) for line in data]))
after_1 = dt.datetime.now()
#Part 2
long_data = ""
for line in data:
    long_data += line

print(shortest_instructions(long_data))
end = dt.datetime.now()

print(f'Read: {start - before_open}')
print(f'Part 1: {after_1 - start}')
print(f'Part 2: {end - after_1}')