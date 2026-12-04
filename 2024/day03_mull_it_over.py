import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle, as_list, is_example

YEAR = 2024
DAY = 3
EXAMPLE_SOLUTIONS = {1: [161, None], 2: [None, 48]}
REAL_SOLUTIONS = {1: 179571322, 2: 103811193}


def mul(x: int, y: int) -> int:
    return x * y


def do() -> bool:
    return True


def dont() -> bool:
    return False


def parse(puzzle: Puzzle):
    return puzzle.content


def part1(data):
    muls = re.findall(r"mul\(\d{1,3},\d{1,3}\)", data)
    return sum([eval(m) for m in muls])


def part2(data):
    muls = re.findall(r"mul\(\d{1,3},\d{1,3}\)|do\(\)|don\'t\(\)", data)
    enabled = True
    total = 0
    for m in muls:
        result = eval(m.replace("'", ""))
        if type(result) is bool:
            enabled = result

        if enabled and type(result) is int:
            total += result

    return total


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
