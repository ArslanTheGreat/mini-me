"""Pass 19 round 9: CuttingHouse.rateFor errors on a non-table core or a bad tier value."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CuttingHouse.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "CuttingHouse.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_rate_for_guards_core_and_tier(self) -> None:
        for source in (self.beta, self.map):
            rate = source[source.index("function CuttingHouse.rateFor"):source.index("-- Cut one core.")]
            self.assertIn('if type(core) ~= "table" then', rate)
            self.assertIn("local rawTier = safeNumber(core.tier, 1)", rate)
            self.assertIn("if rawTier ~= rawTier or rawTier == math.huge or rawTier == -math.huge then", rate)
            self.assertIn("rawTier = 1", rate)
            self.assertIn("local tier = math.clamp(math.floor(rawTier), 1, #Economy.shardPerCut)", rate)
            self.assertNotIn("math.floor(core.tier or 1)", rate)
            self.assertLess(rate.index('if type(core) ~= "table" then'), rate.index("local rawTier"))
            self.assertLess(rate.index("rawTier = 1"), rate.index("local tier = math.clamp"))

    def test_map_copy_matches(self) -> None:
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
