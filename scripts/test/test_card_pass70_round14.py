"""Target 4 respawn clears trail, refreshes state, enforces one card and reapplies visibility."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_respawn_restores_once(self) -> None:
        report_text(self)
        src = comp()
        block = between(src, "player.CharacterAdded:Connect(function()", "player.CharacterRemoving:Connect(function()")
        self.assertIn("spawnToken += 1", block)
        self.assertLess(block.index("table.clear(smoothed)"), block.index("task.wait(0.6)"))
        self.assertLess(block.index("refresh()"), block.index("enforceSingleCards()"))
        self.assertLess(block.index("enforceSingleCards()"), block.index("applyCardVisibility()"))
        self.assertIn("lastRootPos = nil", block)
        self.assertIn("lastRiding = false", block)

if __name__ == "__main__":
    unittest.main(verbosity=2)
