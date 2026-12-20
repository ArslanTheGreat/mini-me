"""Target 1 travel arrival has one card per party slot with no left-behind copy."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_travel_one_copy(self) -> None:
        report_text(self)
        src = comp()
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function enforceSingleCards()", src)
        self.assertIn("for _, child in ipairs(folder:GetChildren()) do", src)
        self.assertIn('child:IsA("BasePart") and not keep[child]', src)
        self.assertIn("snapCompanionFollow()", loop_src())
        self.assertIn("lastRootPos = nil", between(src, "player.CharacterAdded:Connect(function()", "player.CharacterRemoving:Connect(function()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
