"""Pass 17 round 14: TownDresser accent sash can touch-trigger."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TownDresser.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "TownDresser.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass17Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.dress = self.beta[self.beta.index("local function dressOne"):self.beta.index("-- Every one turns")]

    def test_sash_non_touching(self) -> None:
        self.assertIn("sash.CanTouch = false", self.dress)
        self.assertLess(self.dress.index("sash.CanTouch = false"), self.dress.index("sash.Parent = model"))

    def test_sash_other_flags_kept(self) -> None:
        for flag in ("sash.CanCollide = false", "sash.CanQuery = false", "sash.Massless = true"):
            self.assertIn(flag, self.dress)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
