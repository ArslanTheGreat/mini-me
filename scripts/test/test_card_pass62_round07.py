"""Pass 62 round 07: switching a rank filter and back to ALL redraws with fresh roster counts and no stale filter."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_filter_switch_and_back(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        tier_handler = between(src, "tierButton.Activated:Connect(function()", "tierButtons[name] = tierButton")
        for token in ("tierFilter = name", "scrollTopForFilter()", "for fname, fb in pairs(tierButtons) do", "drawPageNow()"):
            self.assertIn(token, tier_handler, token)
        self.assertLess(tier_handler.index("for fname, fb in pairs(tierButtons) do"), tier_handler.index("drawPageNow()"))
        family_handler = between(src, "b.Activated:Connect(function()", "filterButtons[name] = b")
        self.assertIn("familyFilter = name", family_handler)
        self.assertIn("drawPageNow()", family_handler)
        self.assertIn("refreshTierCounts()", src[src.index("function drawPageNow()"):])
        self.assertIn('countLabel:SetAttribute("TierFilter", tierFilter)', src)
        self.assertIn('countLabel:SetAttribute("FamilyFilter", familyFilter)', src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
