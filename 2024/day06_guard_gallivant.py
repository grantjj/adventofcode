import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Direction, Grid, GridPoint, Puzzle, as_list, is_example

YEAR = 2024
DAY = 6
EXAMPLE_SOLUTIONS = {1: 41, 2: 6}
REAL_SOLUTIONS = {1: 5239, 2: 1753}


OBSTACLE = "#"


class Guard:
    def __init__(self, gridpoint, bearing):
        self.point = gridpoint
        self.bearing = bearing

    @property
    def x(self):
        return self.point[0]

    @property
    def y(self):
        return self.point[1]

    def turn(self, rotation: str = "cw") -> None:
        axes = Direction.cardinals()
        quarter_turns = {"cw": 1, "ccw": -1}[rotation]
        self.bearing = axes[(axes.index(self.bearing) + quarter_turns) % len(axes)]

    def step(self) -> None:
        self.point = self.next_step

    @property
    def next_step(self) -> GridPoint:
        x, y = self.point
        dx, dy = self.bearing.value
        return (x + dx, y + dy)

    def __str__(self):
        return f"Position: {self.x, self.y}, Bearing: {self.bearing}"


def start_guard(grid: Grid) -> Guard:
    (start,) = grid.find_points("^")
    return Guard(start, Direction.NORTH)


def parse(puzzle: Puzzle):
    return Grid.from_text(puzzle.content)


def advance(guard: Guard, grid: Grid) -> bool:
    ahead = grid.get(guard.next_step)
    if ahead is None:
        # guard about to step off grid
        return False
    if ahead == OBSTACLE:
        guard.turn("cw")
    else:
        guard.step()
    return True


def loops(guard: Guard, grid: Grid) -> bool:
    walker = Guard(guard.point, guard.bearing)
    seen = {(walker.point, walker.bearing)}
    while advance(walker, grid):
        state = (walker.point, walker.bearing)
        if state in seen:
            return True
        seen.add(state)
    return False


def part1(data):
    guard = start_guard(data)
    visited = {guard.point}
    while advance(guard, data):
        visited.add(guard.point)

    return len(visited)


def part2(data):
    # pass
    guard = start_guard(data)
    # the cells the guard has walked on, to skip them as obstacle candidates
    visited = {guard.point}
    count = 0
    while (ahead := data.get(guard.next_step)) is not None:
        candidate = guard.next_step
        # if the next spot is not an obstalce and we haven't see it before
        # throw an obstacle there and see what if it loops
        # skip the points we have already walked on since if there was an obstacle there
        # we wouldn't have walked on it
        if ahead != OBSTACLE and candidate not in visited:
            data[candidate] = OBSTACLE
            if loops(guard, data):
                count += 1
            # reset the candidate
            data[candidate] = ahead
        # let the guard continue so we can keep checking
        advance(guard, data)
        visited.add(guard.point)
    return count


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
