"""Map audit pass 29 round 5: CuttingHouse.rateFor indexes raw Economy.shardPerCut (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round5(unittest.TestCase):
    def test_rate_for_shard_per_cut_guard(self) -> None:
        for raw in pair("CuttingHouse"):
            block = raw[raw.index("function CuttingHouse.rateFor(core, gradeBonus)"):raw.index("-- Cut one core.")]
            self.assertIn('if type(Economy) ~= "table" or type(Economy.shardPerCut) ~= "table" or #Economy.shardPerCut == 0 then', block)
            self.assertIn("local tier = math.clamp(math.floor(rawTier), 1, #Economy.shardPerCut)", block)
            self.assertIn("local row = Economy.shardPerCut[tier]", block)
            self.assertLess(block.index('type(Economy.shardPerCut) ~= "table"'), block.index("#Economy.shardPerCut"), block)

if __name__ == "__main__":
    unittest.main()
