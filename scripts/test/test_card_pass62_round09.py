"""Pass 62 round 09: the companion folder keeps one card per id and slot and destroys orphans."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_enforce_single_cards(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function enforceSingleCards()", src)
        block = enforce_src(src)
        for token in ("local function enforceSingleCards()", "local keep = {}", "local seenId = {}", "local seenSlot = {}", "not seenId[c.girlId]", "not seenSlot[c.slot]", "c.part:Destroy()", "cards = unique", 'child:IsA("BasePart")', "child:Destroy()"):
            self.assertIn(token, block, token)
        self.assertIn("enforceSingleCards()", between(src, "local function rebuildCards()", "-- Pass 169"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
