"""Pass 17 round 11: RusticShapes hides old balls and cliff moss without clearing collision/query/touch."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticShapes.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "RusticShapes.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.cliff = self.beta[self.beta.index("local function guardCliffGardens"):self.beta.index("local function part(")]
        self.hide = self.beta[self.beta.index("built += added - before"):self.beta.index("hidden += 1", self.beta.index("built += added - before")) + len("hidden += 1")]

    def test_cliff_garden_hide_clears_flags(self) -> None:
        for flag in ("d.CanCollide = false", "d.CanQuery = false", "d.CanTouch = false"):
            self.assertIn(flag, self.cliff)
            self.assertLess(self.cliff.index(flag), self.cliff.index('d:SetAttribute("HG_HidBy", "RusticShapes")'))

    def test_main_hide_clears_flags(self) -> None:
        for flag in ("d.CanCollide = false", "d.CanQuery = false", "d.CanTouch = false"):
            self.assertIn(flag, self.hide)
            self.assertLess(self.hide.index(flag), self.hide.index("hidden += 1"))

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
