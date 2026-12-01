from collections import Counter
from math import prod

# Read data
with open("input-01.txt") as f:
    data: list[int] = [int(line) for line in f]

#Process and part 1
counts: Counter = Counter(data)
uniques: list[int] = list(set(data))

uniques.sort(key = lambda x: counts[x])

print(prod(uniques[-3:]))

#Part 2
print(prod(uniques[:3]))