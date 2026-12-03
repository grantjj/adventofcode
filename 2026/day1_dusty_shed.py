import sys
from collections import Counter
from math import prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle, as_list, is_example

YEAR = 2026
DAY = 1
EXAMPLE_SOLUTIONS = {1: 186276, 2: 193050}
REAL_SOLUTIONS = {1: 11420235, 2: 54025476}


def parse(puzzle: Puzzle):
    return puzzle.lines()


def part1(data):
    return prod([int(id) for id, _ in Counter(data).most_common(3)])


def part2(data):
    return prod([int(id) for id, _ in Counter(data).most_common()[: -3 - 1 : -1]])


def main():
    example = is_example()
    # puzzle = Puzzle(YEAR, DAY, example=example)

    if example:
        puzzles = Puzzle.examples(YEAR, DAY)
        pairs = zip(
            puzzles,
            as_list(EXAMPLE_SOLUTIONS[1]),
            as_list(EXAMPLE_SOLUTIONS[2]),
            strict=True,
        )
        for puzzle, solution1, solution2 in pairs:
            data = parse(puzzle)
            puzzle.check(part1(data), solution1)
            puzzle.check(part2(data), solution2)

    else:
        data = parse(Puzzle.load(YEAR, DAY))
        p1 = part1(data)
        print(f"Part 1: {p1}")
        p2 = part2(data)
        print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
