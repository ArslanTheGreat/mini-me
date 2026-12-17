"""Pass 19 round 7: CuttingHouse.rateFor trusts a NaN or infinite core.tier into the rate table."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CuttingHouse.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "CuttingHouse.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_rate_for_sanitizes_tier(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("function CuttingHouse.rateFor(core, gradeBonus)"):source.index("-- Cut one core.")]
            self.assertIn("local rawTier = tonumber(core and core.tier) or 1", block)
            self.assertIn("rawTier ~= rawTier or rawTier == math.huge or rawTier == -math.huge", block)
            self.assertIn("local tier = math.clamp(math.floor(rawTier), 1, #Economy.shardPerCut)", block)
            self.assertIn("local shards = row[CuttingHouse.gradeNameFor(core, gradeBonus)]", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
