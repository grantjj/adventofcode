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
