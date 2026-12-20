"""Target 4 B hide still works after respawn with cardsOn preserved."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_b_after_respawn(self) -> None:
        doc = report_text(self)
        src = comp()
        remov = between(src, "player.CharacterRemoving:Connect(function()", "player.CharacterAdded:Connect(function()") if "player.CharacterRemoving:Connect(function()" in src[:src.index("player.CharacterAdded:Connect(function()")] else ""
        self.assertNotIn("cardsOn =", between(src, "player.CharacterRemoving:Connect(function()", "-- ---------------------------------------------------------------- the trail"))
        self.assertNotIn("cardsOn =", between(src, "player.CharacterAdded:Connect(function()", "player.CharacterRemoving:Connect(function()") if src.index("player.CharacterAdded:Connect(function()") < src.index("player.CharacterRemoving:Connect(function()") else "")
        b = between(src, "if input.KeyCode == Enum.KeyCode.B then", "changedEvent.OnClientEvent:Connect")
        self.assertIn("cardsOn = not cardsOn", b)
        self.assertIn("applyCardVisibility()", b)
        self.assertIn("Target 4", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
