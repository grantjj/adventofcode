import sys
from itertools import count, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import Puzzle, as_list, is_example, year_day

YEAR, DAY = year_day(__file__)
EXAMPLE_SOLUTIONS = {1: [4268], 2: [35332647]}
REAL_SOLUTIONS = {1: 25131, 2: None}

DEFAULT_DISPLAY = "0"


class Microwave:
    def __init__(self, buttons: list[str], max_display_length: int | None = None):
        self.buttons: list[str] = buttons
        self._display: str = DEFAULT_DISPLAY
        self.max_display_length = max_display_length

    @property
    def display(self) -> str:
        return self._display

    @display.setter
    def display(self, value: str):
        if self.max_display_length is None or len(value) <= self.max_display_length:
            self._display = value

    def press(self, button: str):
        if button == "bksp":
            self.bksp()
        elif button == "oct":
            self.octal()
        elif button[0] == "*":
            self.mult(int(button[1:]))
        elif button[0] == "/":
            self.div_floor(int(button[1:]))
        elif "->" in button:
            old, new = button.split("->")
            self.replace(old, new)
        else:
            self.append(button)

    def button_combos(self, n: int | None = None):
        lengths = count(1) if n is None else range(1, n + 1)
        for b in lengths:
            yield from product(self.buttons, repeat=b)

    def bksp(self):
        if len(self.display) == 1:
            self.display = DEFAULT_DISPLAY
        else:
            self.display = self.display[:-1]

    def octal(self):
        self.display = format(int(self.display), "o")

    def append(self, number: str):
        if self.display == DEFAULT_DISPLAY:
            self.display = number
        else:
            self.display += number

    def mult(self, number: int):
        self.display = str(int(self.display) * number)

    def div_floor(self, number: int):
        self.display = str(int(self.display) // number)

    def replace(self, old: str, new: str):
        self.display = self.display.replace(old, new) or DEFAULT_DISPLAY

    def reset(self):
        self.display = DEFAULT_DISPLAY


def parse(puzzle: Puzzle):
    return [c.strip("[]") for c in puzzle.content.split()]


def part1(data):
    fancy_microwave = Microwave(data)
    numbers = set()
    for combo in fancy_microwave.button_combos(n=3):
        for button in combo:
            fancy_microwave.press(button)

        numbers.add(int(fancy_microwave.display))
        fancy_microwave.reset()

    return sum(numbers)


def part2(data):
    fancy_microwave = Microwave(data, max_display_length=4)
    seen = {fancy_microwave.display}
    to_expand = {fancy_microwave.display}
    while to_expand:
        current_display = to_expand.pop()
        fancy_microwave.display = current_display
        for button in fancy_microwave.buttons:
            fancy_microwave.press(button)
            if fancy_microwave.display not in seen:
                to_expand.add(fancy_microwave.display)
                seen.add(fancy_microwave.display)
            fancy_microwave.display = current_display

    return sum({int(number) for number in seen})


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
