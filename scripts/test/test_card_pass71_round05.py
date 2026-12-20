"""Target 2 idle settle constants and stillness tracker reset on movement and respawn."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_idle_settle_constants(self) -> None:
        doc = report_text(self)
        src = comp()
        self.assertIn("local IDLE_SETTLE_SECONDS = 1.2", src)
        self.assertIn("local STILL_EPSILON = 0.08", src)
        loop = loop_src()
        self.assertIn("local lastMovePos = nil", src)
        self.assertIn("local stillFor = 0", src)
        self.assertIn("if moved <= STILL_EPSILON then", loop)
        self.assertIn("local settled = stillFor >= IDLE_SETTLE_SECONDS", loop)
        self.assertIn("lastMovePos = nil", between(src, "player.CharacterAdded:Connect(function()", "player.CharacterRemoving:Connect(function()"))
        self.assertIn("lastMovePos = nil", between(src, "player.CharacterRemoving:Connect(function()", "-- ---------------------------------------------------------------- the trail"))
        self.assertIn("Target 2", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
