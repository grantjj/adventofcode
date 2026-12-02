import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle

EXAMPLE_SOLUTIONS = {1: 21, 2: 33}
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


def parse(puzzle: Puzzle):
    return list(puzzle.text())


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


def main():
    example = "--example" in sys.argv
    puzzle = Puzzle(2026, 2, example=example)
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
