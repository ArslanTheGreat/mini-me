"""Pass 19 round 2: DeepWell load keeps NaN, infinite, negative and fractional saved numbers."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "DeepWell.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_saved_numbers_are_whole_and_finite(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function safeWhole(value, cap)", source)
            guard = "if n == nil or n ~= n or n == math.huge or n == -math.huge or n < 0 then"
            self.assertIn(guard, source)
            load = source[source.index("local function load(player: Player)"):source.index("for _, player in ipairs(Players:GetPlayers())")]
            for phrase in (
                "p.dust = safeWhole(p.dust, 1000000000000)",
                "p.pityA = safeWhole(p.pityA, 40)",
                "p.pityS = safeWhole(p.pityS, 200)",
                "p.pulls = safeWhole(p.pulls, 1000000000)",
                "p.refundOwed = safeWhole(p.refundOwed, 1000000000)",
            ):
                self.assertIn(phrase, load)
            self.assertLess(load.index("p.dust = tonumber(data.dust) or 0"), load.index("p.dust = safeWhole(p.dust"))
            self.assertLess(load.index("p.refundOwed = tonumber(data.refundOwed) or 0"), load.index("p.refundOwed = safeWhole(p.refundOwed"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
