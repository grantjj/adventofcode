import sys
from collections import defaultdict
from itertools import combinations
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Grid, GridPoint, Puzzle, as_list, is_example, year_day

YEAR, DAY = year_day(__file__)
EXAMPLE_SOLUTIONS = {1: 14, 2: 34}
REAL_SOLUTIONS = {1: 327, 2: 1233}

EMPTY = "."


def get_antennas(grid: Grid) -> dict[str, list[GridPoint]]:
    antennas = defaultdict(list)
    for point, antenna in grid.cells.items():
        if antenna != EMPTY:
            antennas[antenna].append(point)
    return antennas


def parse(puzzle: Puzzle):
    return Grid.from_text(puzzle.content)


def part1(data):
    antinodes = set()
    for points in get_antennas(data).values():
        for p1, p2 in combinations(points, 2):
            dx, dy = p2[0] - p1[0], p2[1] - p1[1]
            nodes = [(p1[0] - dx, p1[1] - dy), (p2[0] + dx, p2[1] + dy)]
            for node in nodes:
                if node in data.cells:
                    antinodes.add(node)

    return len(antinodes)


def part2(data):
    antinodes = set()
    for points in get_antennas(data).values():
        for p1, p2 in combinations(points, 2):
            dx, dy = p2[0] - p1[0], p2[1] - p1[1]
            g = gcd(dx, dy)
            sx, sy = dx // g, dy // g
            x, y = p1
            while (x, y) in data.cells:
                antinodes.add((x, y))
                x, y = x - sx, y - sy
            x, y = p1[0] + sx, p1[1] + sy
            while (x, y) in data.cells:
                antinodes.add((x, y))
                x, y = x + sx, y + sy

    return len(antinodes)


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
