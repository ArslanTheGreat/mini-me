"""Pass 20 round 15: Guidance.tick accepts an infinite BETA_Pick as a bought pickaxe."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_pick_must_be_finite_before_bought(self) -> None:
        for source in (self.beta, self.map):
            tick = source[source.index("local function tick()"):source.index("function Guidance.report")]
            self.assertIn('local pick = player:GetAttribute("BETA_Pick")', tick)
            self.assertIn('if type(pick) == "number" and pick >= 2 then', tick)
            self.assertIn("if pick == pick and pick ~= math.huge and pick ~= -math.huge then", tick)
            self.assertLess(tick.index('if type(pick) == "number" and pick >= 2 then'), tick.index("if pick == pick and pick ~= math.huge and pick ~= -math.huge then"))
            self.assertLess(tick.index("if pick == pick and pick ~= math.huge and pick ~= -math.huge then"), tick.index("s.bought = true"))

    def test_map_keeps_its_map_branches(self) -> None:
        self.assertIn("IS_LM", self.map)


if __name__ == "__main__":
    unittest.main()
