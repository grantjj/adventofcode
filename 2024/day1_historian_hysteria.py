import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle

EXAMPLE_SOLUTIONS = {1: 21, 2: 31}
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
    example = "--example" in sys.argv
    puzzle = Puzzle(2024, 1, example=example)
    data = parse(puzzle)

    p1 = part1(data)
    p2 = part2(data)

    if example:
        puzzle.check(p1, EXAMPLE_SOLUTIONS.get(1))
        puzzle.check(p2, EXAMPLE_SOLUTIONS.get(2))
    else:
        print(f"Part 1: {p1}")
        print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
