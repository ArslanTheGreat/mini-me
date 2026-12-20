"""Target 2 respawn in another zone snaps all cards once with trail and move state cleared."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_respawn_cross_zone_source(self) -> None:
        doc = report_text(self)
        src = comp()
        block = between(src, "player.CharacterAdded:Connect(function()", "player.CharacterRemoving:Connect(function()")
        for token in ("spawnToken += 1", "lastRootPos = nil", "lastRiding = false", "lastMovePos = nil", "stillFor = 0", "table.clear(smoothed)", "task.wait(0.6)", "refresh()", "enforceSingleCards()", "snapCompanionFollow()", "applyCardVisibility()"):
            self.assertIn(token, block, token)
        self.assertLess(block.index("table.clear(smoothed)"), block.index("task.wait(0.6)"))
        self.assertLess(block.index("refresh()"), block.index("enforceSingleCards()"))
        self.assertLess(block.index("enforceSingleCards()"), block.index("snapCompanionFollow()"))
        self.assertLess(block.index("snapCompanionFollow()"), block.index("applyCardVisibility()"))
        self.assertIn("Target 2", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
