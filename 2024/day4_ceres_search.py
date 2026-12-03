import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Grid, Puzzle

EXAMPLE_SOLUTIONS = {1: 18, 2: 9}
REAL_SOLUTIONS = {1: 2573, 2: 1850}


def parse(puzzle: Puzzle):
    return puzzle.text()


def part1(data):
    wordsearch = Grid.from_text(data)
    print(wordsearch)


def part2(data):
    pass


def main():
    example = "--example" in sys.argv
    puzzle = Puzzle(2024, 4, example=example)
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
