"""World pass 8 round 19: VillageReveal.show must clamp a huge or non-finite tier before %d and pair lookups."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VillageReveal.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "VillageReveal.luau"


class T(unittest.TestCase):
    def test_tier_is_finite_and_clamped(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function show(text: string)"):s.index("local function isDropToast")]
            self.assertIn('local tier = tierText and tonumber(tierText) or 1', block, str(p))
            self.assertIn('if type(tier) ~= "number" or tier ~= tier or tier == math.huge or tier == -math.huge then', block, str(p))
            self.assertIn("tier = 1", block, str(p))
            # World pass 15 round 17, source commit ca44a866: show now normalizes Config.tierWeights
            # to a table with at least one entry before the clamp and the tier line.
            self.assertIn("local tierWeights = if type(Config.tierWeights) == \"table\" then Config.tierWeights else {}", block, str(p))
            self.assertIn("tier = math.clamp(math.floor(tier), 1, math.min(#TIER_COLORS, math.max(1, #tierWeights)))", block, str(p))
            self.assertIn('string.format("tier %d of %d", tier, #tierWeights)', block, str(p))
            self.assertLess(block.index("tier = math.clamp"), block.index("string.format(\"tier %d of %d\""), str(p))
            self.assertLess(block.index("tier = math.clamp"), block.index("Mining.oddsOneIn(tier)"), str(p))
            self.assertIn("local tierColor = TIER_COLORS[tier]", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
