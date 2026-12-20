"""Target 2 no prompt flicker: sticky prompt keeps current girl unless clearly closer."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_sticky_prompt_watch(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        watch = watch66_src(server)
        self.assertIn("PROMPT_SWITCH_MARGIN", server)
        self.assertIn("local currentId = findPrompts[player]", watch)
        self.assertIn("local currentSpot, currentDist = nil, math.huge", watch)
        self.assertIn("if f.girl.id == currentId then", watch)
        self.assertIn("currentSpot, currentDist = f, dist", watch)
        self.assertIn("bestDist + PROMPT_SWITCH_MARGIN >= currentDist", watch)
        self.assertIn("best = currentSpot", watch)
        self.assertIn("setFindPrompt(player, best)", watch)
        self.assertNotIn("Cards.meet", watch)
        self.assertIn("no frame by frame switching", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
