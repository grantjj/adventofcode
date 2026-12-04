import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle, as_list, is_example

YEAR = 2024
DAY = 1
EXAMPLE_SOLUTIONS = {1: 11, 2: 31}
REAL_SOLUTIONS = {1: 3574690, 2: 22565391}


def parse(puzzle: Puzzle):
    pairs = [line.split() for line in puzzle.lines()]
    left = [int(a) for a, _ in pairs]
    right = [int(b) for _, b in pairs]
    return left, right


def part1(data):
    left, right = data
    diffs = [abs(l1 - r1) for l1, r1 in zip(sorted(left), sorted(right))]
    return sum(diffs)


def part2(data):
    left, right = data
    right_counts = Counter(right)
    scores = [int(l1) * right_counts.get(l1, 0) for l1 in left]
    return sum(scores)


def main():
    example = is_example()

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
