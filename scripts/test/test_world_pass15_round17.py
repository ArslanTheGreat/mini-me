"""World pass 15 round 17: VillageReveal.show guards Config.tierWeights table.

Fresh fault: show read #Config.tierWeights raw in the clamp and the tier line, so a missing or malformed tier weight list errored the reveal card."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/VillageReveal.luau'
M = ROOT / 'projects/hidden-gems/Client/VillageReveal.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function show(text: string)'):s.index('local function isDropToast')]
            self.assertIn('local tierWeights = if type(Config.tierWeights) == "table" then Config.tierWeights else {}', block, str(p))
            self.assertIn('tier = math.clamp(math.floor(tier), 1, math.min(#TIER_COLORS, math.max(1, #tierWeights)))', block, str(p))
            self.assertIn('string.format("tier %d of %d", tier, #tierWeights)', block, str(p))
            self.assertNotIn('#Config.tierWeights', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
