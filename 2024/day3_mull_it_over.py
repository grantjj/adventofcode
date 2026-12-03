import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle

EXAMPLE_SOLUTIONS = {1: 161, 2: 48}
REAL_SOLUTIONS = {1: 179571322, 2: 103811193}


def mul(x: int, y: int) -> int:
    return x * y


def do() -> bool:
    return True


def dont() -> bool:
    return False


def parse(puzzle: Puzzle):
    return puzzle.text()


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
    example = "--example" in sys.argv
    puzzle = Puzzle(2024, 3, example=example)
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
