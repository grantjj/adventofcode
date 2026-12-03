import sys
from itertools import combinations, permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Grid, Puzzle, as_list, is_example

YEAR = 2026
DAY = 3
EXAMPLE_SOLUTIONS = {
    1: [*[1] * 4, *[2] * 4, 5, 30, *[None] * 8],
    2: [*[None] * 10, *[1] * 4, 6, 6, 5, 196],
}
REAL_SOLUTIONS = {1: 3268, 2: 5575}


def part1(data):
    # print(data)
    x0, x1, y0, y1 = data.bounds
    total_squares = 0
    for y in range(y0, y1 + 1):
        trees = [x for x in range(x0, x1 + 1) if data.get((x, y)) == "#"]
        for p0, p1 in combinations(trees, 2):
            side_length = p1 - p0
            if (
                data.get((p0, side_length + y)) == "#"
                and data.get((p1, side_length + y)) == "#"
            ):
                total_squares += 1
    return total_squares


def part2(data):
    trees = {p for p, val in data.cells.items() if val == "#"}
    total_squares = 0
    for (x1, y1), (x2, y2) in permutations(sorted(trees), 2):
        dx = x2 - x1
        dy = y2 - y1

        # for each permutation, find the dx and dy between the points - assume it is one side of the square
        # the other two points need to be that same dx,dy away from each point
        # but rotated such that dx is dy and dy is dx for those two points.
        # the math is a dot product, the dot product of two points 0 if they are perpendicular
        # so the math works out to go from (dx, dy) to (-dy, dx) for a clockwise 90 degree rotation

        if (x1 - dy, y1 + dx) in trees and (x2 - dy, y2 + dx) in trees:
            total_squares += 1
    return total_squares // 4


def parse(puzzle: Puzzle):
    return Grid.from_text(puzzle.content)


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
