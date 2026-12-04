import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle, as_list, is_example

YEAR = 2024
DAY = 5
EXAMPLE_SOLUTIONS = {1: 143, 2: 123}
REAL_SOLUTIONS = {1: 5329, 2: 5833}


def swap_pages(page_list: list[str], swaps: tuple[str, str]) -> None:
    s1, s2 = (page_list.index(s) for s in swaps)
    page_list[s1], page_list[s2] = page_list[s2], page_list[s1]


def first_violation(page_list: list[str], rules: set[str]) -> tuple[str, str] | None:
    for c in combinations(page_list, 2):
        violation = "|".join(reversed(c))
        if violation in rules:
            return c[::-1]


def parse(puzzle: Puzzle):
    rules, updates = puzzle.blocks()
    return set(rules), updates


def part1(data):
    rules, updates = data
    middle_pages = 0
    for update in updates:
        pages = update.split(",")
        if not first_violation(pages, rules):
            middle_pages += int(pages[len(pages) // 2])

    return middle_pages


def part2(data):
    rules, updates = data
    middle_pages = 0
    for update in updates:
        pages = update.split(",")

        if first_violation(pages, rules):
            while swaps := first_violation(pages, rules):
                swap_pages(pages, swaps)
            middle_pages += int(pages[len(pages) // 2])

    return middle_pages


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
