import argparse
import re
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path

ROOT = Path(__file__).parent

GridPoint = tuple[int, int]
Cells = dict[GridPoint, str | int]


def year_day(script: str) -> tuple[int, int]:
    path = Path(script).resolve()
    day = re.match(r"day(\d+)_", path.stem)
    if not (path.parent.name.isdigit() and day):
        raise SystemExit(f"Can't read year/day from {path}")
    return int(path.parent.name), int(day.group(1))


def is_example() -> bool:
    parser = argparse.ArgumentParser()
    parser.add_argument("-e", "--example", action="store_true")
    return parser.parse_args().example


def as_list(x) -> list:
    return x if isinstance(x, list) else [x]


@dataclass
class Puzzle:
    year: int
    day: int
    content: str = field(repr=False)
    example: bool = False

    @staticmethod
    def _path(year, day, example) -> Path:
        suffix = "example" if example else "input"
        return ROOT / str(year) / "data" / f"day{day:02d}_{suffix}.txt"

    @classmethod
    def load(cls, year, day) -> "Puzzle":
        content = cls._path(year, day, False).read_text().rstrip("\n")
        return cls(year, day, content)

    @classmethod
    def examples(cls, year, day, sep="\n=====\n") -> list["Puzzle"]:
        contents = cls._path(year, day, True).read_text().split(sep)
        # control for trailing separator with no puzzle
        stripped = (c.rstrip("\n") for c in contents)
        return [cls(year, day, c, example=True) for c in stripped if c]

    def lines(self) -> list[str]:
        return self.content.splitlines()

    def blocks(self) -> list[list[str]]:
        return [b.splitlines() for b in self.content.split("\n\n")]

    def split(self, sep: str) -> list[str]:
        return self.content.split(sep)

    def check(self, value, expected):
        if self.example and expected is not None:
            msg = f"Day {self.day} >>> {value}"
            if value != expected:
                raise SystemExit(f"{msg} FAILED: expected {expected}.")
            print(f"{msg} Example passed.")


class Grid:
    def __init__(self, cells: Cells):
        self.cells = cells

    @classmethod
    def from_text(cls, text: str) -> "Grid":
        return cls(
            {
                (x, y): val
                for y, line in enumerate(text.splitlines())
                for x, val in enumerate(line)
            }
        )

    @property
    def bounds(self) -> tuple[int, int, int, int]:
        xs = [x for x, _ in self.cells]
        ys = [y for _, y in self.cells]
        return min(xs), max(xs), min(ys), max(ys)

    def __str__(self):
        if not self.cells:
            return ""
        xmin, xmax, ymin, ymax = self.bounds
        return "\n".join(
            "".join(str(self.cells.get((x, y), " ")) for x in range(xmin, xmax + 1))
            for y in range(ymin, ymax + 1)
        )

    def __repr__(self):
        return f"Grid({len(self.cells)} cells)"

    def __setitem__(self, point: GridPoint, value: str | int) -> None:
        self.cells[point] = value

    def get(self, point: GridPoint, default=None):
        return self.cells.get(point, default)

    def find_points(self, value: str | int) -> set[GridPoint]:
        return {p for p, val in self.cells.items() if val == value}


class Direction(Enum):
    NORTH = (0, -1)
    NORTHEAST = (1, -1)
    EAST = (1, 0)
    SOUTHEAST = (1, 1)
    SOUTH = (0, 1)
    SOUTHWEST = (-1, 1)
    WEST = (-1, 0)
    NORTHWEST = (-1, -1)

    @classmethod
    def cardinals(cls):
        return [cls.NORTH, cls.EAST, cls.SOUTH, cls.WEST]

    @classmethod
    def intermediates(cls):
        return [cls.NORTHEAST, cls.SOUTHEAST, cls.SOUTHWEST, cls.NORTHWEST]

    @classmethod
    def adjacents(cls):
        return list(cls)

    @property
    def dx(self):
        return self.value[0]

    @property
    def dy(self):
        return self.value[1]
