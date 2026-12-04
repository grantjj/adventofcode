import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Direction, Grid, Puzzle, as_list, is_example

YEAR = 2024
DAY = 4
EXAMPLE_SOLUTIONS = {1: 18, 2: 9}
REAL_SOLUTIONS = {1: 2573, 2: 1850}


def parse(puzzle: Puzzle):
    return Grid.from_text(puzzle.content)


def part1(data):
    x_s = data.find_points("X")
    word = "MAS"
    total_xmas = 0
    for x, y in x_s:
        for d in Direction:
            mas = "".join(
                data.get((x + d.dx * n, y + d.dy * n), "!")
                for n in range(1, len(word) + 1)
            )

            total_xmas += mas == word

    return total_xmas


def part2(data):
    a_s = data.find_points("A")
    total_xmas = 0
    for x, y in a_s:
        diagonals = [
            "".join(
                data.get((x + d.dx, y + d.dy), "!")
                for d in [Direction.NORTHEAST, Direction.SOUTHWEST]
            ),
            "".join(
                data.get((x + d.dx, y + d.dy), "!")
                for d in [Direction.NORTHWEST, Direction.SOUTHEAST]
            ),
        ]
        if all(diagonal in ("MS", "SM") for diagonal in diagonals):
            total_xmas += 1
    return total_xmas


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
