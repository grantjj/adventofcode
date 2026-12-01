from collections import Counter
from math import prod

EXAMPLE_FILE = "data/day1_example.txt"
with open(EXAMPLE_FILE) as f:
    ids = f.read().splitlines()

solution = prod([int(id) for id, _ in Counter(ids).most_common(3)])
print(solution)


INPUT_FILE = "data/day1_input.txt"
with open(INPUT_FILE) as f:
    ids = f.read().splitlines()

solution = prod([int(id) for id, _ in Counter(ids).most_common(3)])
print(solution)

n = 3
solution = prod([int(id) for id, _ in Counter(ids).most_common()[: -n - 1 : -1]])
print(solution)
