from collections import Counter
from math import prod

# Read data
with open("input-01.txt") as f:
    data: list[int] = [int(line) for line in f]

#Process and part 1
uniques = [x[0] for x in Counter(data).most_common()]

print(prod(uniques[:3]))

#Part 2
print(prod(uniques[-3:]))