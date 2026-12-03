import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle, as_list, is_example

YEAR = 2026
DAY = 2
EXAMPLE_SOLUTIONS = {
    1: [16, 11, 30, 35, None, None, None],
    2: [None, None, None, None, 33, 55, 103],
}
REAL_SOLUTIONS = {1: 3268, 2: 5575}

WAYPOINTS = list("roygbv")


def distance_to_next_waypoint(start, target, waypoints):
    n = len(waypoints)
    for step in range(1, n + 1):
        if waypoints[(start + step) % n] == target:
            return step


def walk_distance(stops, waypoints):
    current_index = 0
    total = 0
    for stop in stops:
        d = distance_to_next_waypoint(current_index, stop, waypoints)
        current_index = (current_index + d) % len(waypoints)
        total += d
    return total


def part1(data):
    return walk_distance(data, WAYPOINTS)


def part2(data):

    # sort waypoints by largest distance between them
    order = sorted(
        WAYPOINTS,
        key=lambda w: distance_to_next_waypoint(0, w, WAYPOINTS),
        reverse=True,
    )
    rank = {w: i for i, w in enumerate(order)}
    return walk_distance(sorted(data, key=rank.get), WAYPOINTS)


def parse(puzzle: Puzzle):
    return list(puzzle.content)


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
