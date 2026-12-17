"""Pass 19 round 18: map Guide.buy indexes Guidebook.floors with a NaN or fractional floor."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDE = ROOT / "projects" / "hidden-gems" / "Server" / "Guide.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.source = text(GUIDE)

    def test_buy_validates_floor_before_indexing(self) -> None:
        self.assertIn("local function pageFloor(value)", self.source)
        self.assertIn("if n == nil or n ~= n or n == math.huge or n == -math.huge or n ~= math.floor(n) then", self.source)
        self.assertIn("return nil", self.source)
        start = self.source.index("function Guide.buy(player, floor)")
        block = self.source[start:self.source.index("if Guidebook.isFree(floor) then", start)]
        self.assertIn("floor = pageFloor(floor)", block)
        self.assertIn("local page = floor and Guidebook.floors[floor]", block)


if __name__ == "__main__":
    unittest.main()
