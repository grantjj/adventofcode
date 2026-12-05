import operator
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle, as_list, is_example, year_day

YEAR, DAY = year_day(__file__)

EXAMPLE_SOLUTIONS = {1: 3749, 2: 11387}
REAL_SOLUTIONS = {1: 2664460013123, 2: 426214131924213}

OPS = (operator.add, operator.mul, operator.concat)


def parse(puzzle: Puzzle):
    equations = [
        (int(test), [int(n) for n in nums.split()])
        for test, nums in (line.split(": ") for line in puzzle.lines())
    ]
    return equations


def check_valid(solution: int, numbers: list[int], operators: list[callable]) -> bool:
    # # we put validity check into its own method since a equation
    # # can be valid in more than one way, we don't want to double count
    # for ops in product(operators, repeat=len(numbers) - 1):
    #     # repeat the operation for every space between numbers
    #     total = numbers[0]
    #     for op, n in zip(ops, numbers[1:]):
    #         if op == operator.concat:
    #             total = int(op(str(total), str(n)))
    #         else:
    #             total = op(total, n)
    #     if total == solution:
    #         return True
    # return False
    # this is the recursion solution, going backwards across the numbers
    def go(target: int, i: int) -> bool:
        # i is the index of the number we are profiling
        # at the start, it is the last number
        n = numbers[i]
        if i == 0:
            # this occurs when we are at the first number in the equation
            # return a boolean if the first number is our target (more to come on this)
            return target == n
        if target > n and go(target - n, i - 1):
            # here we check if the solution/target is created by subtracting the value at index i
            # if the last step was + n, the earlier total was target - n.
            return True
        if target % n == 0 and go(target // n, i - 1):
            # if the last step was * n, the earlier total was target // n.
            return True
        s, t = str(target), str(n)
        if (  # noqa: SIM103
            operator.concat in operators
            and len(s) > len(t)
            and s.endswith(t)
            and go(int(s[: -len(t)]), i - 1)
        ):
            return True
        return False

    return go(solution, len(numbers) - 1)


def part1(data):
    return sum(
        solution
        for solution, numbers in data
        if check_valid(solution, numbers, OPS[:2])
    )


def part2(data):
    return sum(
        solution for solution, numbers in data if check_valid(solution, numbers, OPS)
    )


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
