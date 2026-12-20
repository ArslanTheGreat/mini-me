"""Target 4 death removing hides cards and destroys orphans so no ghost copy stays at death spot."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_death_hides_ghost(self) -> None:
        report_text(self)
        src = comp()
        block = between(src, "player.CharacterRemoving:Connect(function()", "-- ---------------------------------------------------------------- the trail")
        self.assertIn("spawnToken += 1", block)
        self.assertIn("table.clear(smoothed)", block)
        self.assertIn("hideAllCards()", block)
        self.assertIn("enforceSingleCards()", block)
        self.assertIn("lastRootPos = nil", block)
        self.assertIn("lastRiding = false", block)
        self.assertLess(block.index("hideAllCards()"), block.index("enforceSingleCards()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
