import sys
from itertools import chain, pairwise
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle

EXAMPLE_SOLUTIONS = {1: 2, 2: 4}
REAL_SOLUTIONS = {1: 442, 2: 493}


def safety_check(report):
    diffs = [a - b for a, b in pairwise(report)]
    return all(1 <= d <= 3 for d in diffs) or all(-3 <= d <= -1 for d in diffs)


def parse(puzzle: Puzzle):
    reports = [[int(level) for level in line.split()] for line in puzzle.lines()]
    return reports


def part1(data):
    safe_reports = 0
    for report in data:
        if safety_check(report):
            safe_reports += 1
    return safe_reports


def part2(data):
    safe_reports = 0
    for report in data:
        candidates = chain(
            [report],
            (report[:n] + report[n + 1 :] for n in range(len(report))),
        )
        if any(safety_check(c) for c in candidates):
            safe_reports += 1

    return safe_reports


def main():
    example = "--example" in sys.argv
    puzzle = Puzzle(2024, 2, example=example)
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
