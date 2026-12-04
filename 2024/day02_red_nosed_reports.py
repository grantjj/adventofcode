import sys
from itertools import chain, pairwise
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle, as_list, is_example

YEAR = 2024
DAY = 2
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
