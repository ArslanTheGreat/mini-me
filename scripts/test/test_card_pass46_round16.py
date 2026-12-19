"""Pass 46 round 16: tier tabs exist for all five tiers plus ALL and stay tappable."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, ROSTER, read, mirror


class T(unittest.TestCase):
    def test_tier_tabs_present(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        for token in (
            "local tierFilter = \"ALL\"",
            "local tierButtons = {}",
            "local tierOrder = {}",
            "local function makeTier(name, label)",
            'makeTier("ALL", "ALL")',
            "for _, tier in ipairs(Roster.tiers) do",
            "makeTier(tier, string.upper(tier))",
            "local tierBar = Instance.new(\"Frame\")",
        ):
            self.assertIn(token, src, token)
        roster = read(ROSTER)
        for tier in ("Prism", "Radiant", "Lustrous", "Polished", "Rough"):
            self.assertIn(tier, roster)
        tier_fn = src[src.index("local function makeTier(name, label)"):src.index('makeTier("ALL", "ALL")')]
        self.assertIn("tierButton.Size = UDim2.fromOffset(84, FILTER_H)", tier_fn)
        self.assertIn("tierButton.TextScaled = false", tier_fn)
        self.assertIn("tierButton.Activated:Connect(function()", tier_fn)
        self.assertIn("tierFilter = name", tier_fn)
        self.assertIn("drawPageNow()", tier_fn)


if __name__ == "__main__":
    unittest.main(verbosity=2)
