"""Pass 17 round 4: RushHud lost its pass 15 finite and write guards in the Round 14 sync."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "RushHud.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "RushHud.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.draw = self.beta[self.beta.index("local function drawLine()"):self.beta.index("local function refresh()")]
        self.refresh = self.beta[self.beta.index("local function refresh()"):self.beta.index("local guideBound")]

    def test_drawline_finite_guard(self) -> None:
        self.assertIn('local finite = type(left) == "number" and left == left and left ~= math.huge and left ~= -math.huge', self.draw)
        self.assertIn("local secs = if finite then math.max(0, math.floor(left)) else 0", self.draw)
        self.assertLess(self.draw.index("local finite ="), self.draw.index("local secs ="))

    def test_refresh_write_guard(self) -> None:
        self.assertIn("if nowOpen ~= open then", self.refresh)
        self.assertIn("if open then\n\t\t\tdrawLine()\n\t\tend", self.refresh)
        self.assertIn("local showLine = open and not blocked", self.refresh)
        self.assertIn("if showLine ~= lastLineVisible then", self.refresh)

    def test_map_copy_has_both_guards(self) -> None:
        self.assertEqual(self.map, self.beta)
        self.assertIn("local finite = type(left) == \"number\" and left == left and left ~= math.huge and left ~= -math.huge", self.map)
        self.assertIn("if nowOpen ~= open then", self.map)
        self.assertIn("local showLine = open and not blocked", self.map)


if __name__ == "__main__":
    unittest.main()
