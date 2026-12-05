import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle, as_list, is_example

YEAR = 2026
DAY = 4
EXAMPLE_SOLUTIONS = {1: [16, None], 2: [None, 16]}
REAL_SOLUTIONS = {1: 8124, 2: 1574}


WILDCARD = "?"


def can_repeat_with_period(code, p):
    # slot r holds code[r], code[r + p], code[r + 2p], ... and all of them must end up
    # the same colour. A "?" can take any colour, so period p is possible
    # unless some slot holds two different real colours.
    return all(len({ch for ch in code[r::p] if ch != WILDCARD}) <= 1 for r in range(p))


def fewest_period(code):
    # try periods from shortest up. Period len(code) always works (one character
    # per slot), so a code with no shorter repeat gets its own length.
    return next(p for p in range(1, len(code) + 1) if can_repeat_with_period(code, p))


def parse(puzzle: Puzzle):
    return puzzle.lines()


def part1(data):
    return sum(fewest_period(code) for code in data)


def part2(data):
    code = "".join(data)
    return fewest_period(code)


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
