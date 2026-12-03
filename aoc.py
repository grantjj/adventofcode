from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).parent


@dataclass
class Puzzle:
    year: int
    day: int
    example: bool = False

    @property
    def path(self) -> Path:
        suffix = "example" if self.example else "input"
        return ROOT / str(self.year) / "data" / f"day{self.day}_{suffix}.txt"

    def text(self) -> str:
        return self.path.read_text().rstrip("\n")

    def lines(self) -> list[str]:
        return self.text().splitlines()

    def blocks(self) -> list[list[str]]:
        return [b.splitlines() for b in self.text().split("\n\n")]

    def split(self, sep: str) -> list[str]:
        return self.text().split(sep)

    def check(self, value, expected):
        print(f"Day {self.day} >>> {value}")
        if self.example:
            assert value == expected, f"example expected {expected}, got {value}"
            print("Example passed.")


GridPoint = tuple[int, int]
Cells = dict[GridPoint, str | int]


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

    def get(self, point: GridPoint, default=None):
        return self.cells.get(point, default)
