"""Pass 19 round 16: map GemGrowth trusts NaN steps and missing inventory or wallet tables."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GROWTH = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "GemGrowth.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.source = text(GROWTH)

    def test_step_and_bag_tables_are_sanitized(self) -> None:
        self.assertIn("local function stepOf(value)", self.source)
        self.assertIn("type(value) ~= \"number\" or value ~= value or value == math.huge or value == -math.huge or value < 0", self.source)
        self.assertIn("return math.floor(value)", self.source)
        self.assertIn("return stepOf(p.gemkin[id])", self.source)
        self.assertIn('if type(p.inventory) ~= "table" then', self.source)
        self.assertIn('local inventory = if type(p.inventory) == "table" then p.inventory else {}', self.source)
        self.assertIn('local wallet = if type(p.wallet) == "table" then p.wallet else {}', self.source)
        self.assertIn("return {shards=wallet.shards or 0,fragments=fragments,gems=gems}", self.source)


if __name__ == "__main__":
    unittest.main()
