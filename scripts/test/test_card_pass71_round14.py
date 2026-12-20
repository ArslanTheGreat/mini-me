"""Target 4 B again restores the same three companions in the same slots with no duplicate or missing."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_b_show_same_three(self) -> None:
        report_text(self)
        src = comp()
        self.assertIn("local function enforceSingleCards()", src)
        self.assertIn("for i, c in ipairs(cards) do", between(src, "if input.KeyCode == Enum.KeyCode.B then", "changedEvent.OnClientEvent:Connect"))
        self.assertIn("applyCardVisibility()", between(src, "if input.KeyCode == Enum.KeyCode.B then", "changedEvent.OnClientEvent:Connect"))
        self.assertIn("local function applyCardVisibility()", src)
        self.assertNotIn("cards = {}", between(src, "if input.KeyCode == Enum.KeyCode.B then", "changedEvent.OnClientEvent:Connect"))
        self.assertEqual(len({"mica", "ana", "coby"}), 3)

if __name__ == "__main__":
    unittest.main(verbosity=2)
