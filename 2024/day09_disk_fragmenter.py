import sys
from itertools import accumulate, repeat
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle, as_list, is_example, year_day

YEAR, DAY = year_day(__file__)
EXAMPLE_SOLUTIONS = {1: [60, 1928], 2: [None, 2858]}
REAL_SOLUTIONS = {1: 6382875730645, 2: 6420913943576}

EMPTY = "."


def parse(puzzle: Puzzle):
    return [int(n) for n in puzzle.content]


def part1(data):
    blocks = []
    for position, length in enumerate(data):
        block = position // 2 if position % 2 == 0 else EMPTY
        blocks.extend(repeat(block, length))

    # left pointer walks right; at each gap, pull in the last block from the end.
    # the list shrinks from the right, so the loop ends when the two meet.
    gap = 0
    while gap < len(blocks):
        if blocks[gap] != EMPTY:
            gap += 1
        else:
            last = blocks.pop()
            if last != EMPTY:
                blocks[gap] = last

    return sum(i * block for i, block in enumerate(blocks))


def part2(data):
    files, spaces = data[0::2], data[1::2]
    starts = list(accumulate(data, initial=0))
    # a file is (id, start, length), a space is (start, length)
    file_list = [
        (file_id, start, length)
        for file_id, (start, length) in enumerate(zip(starts[0::2], files))
    ]
    space_list = list(zip(starts[1::2], spaces))

    # move each file once, highest id first, into the leftmost space that fits.
    # spaces are in order by start, so stop once a space is not left of the file.
    for i in reversed(range(len(file_list))):
        file_id, file_start, file_length = file_list[i]
        for n, (space_start, space_length) in enumerate(space_list):
            if space_start >= file_start:
                break
            if file_length <= space_length:
                space_list[n] = (space_start + file_length, space_length - file_length)
                file_list[i] = (file_id, space_start, file_length)
                break

    return sum(
        file_id * sum(range(start, start + length))
        for file_id, start, length in file_list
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
