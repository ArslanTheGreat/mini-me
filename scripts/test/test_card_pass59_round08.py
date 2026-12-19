"""Pass 59 round 08: the saved card data is normalized before the roster copy is built."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_saved_normalizes_before_copy(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        saved = saved_src(src)
        for token in ("rawMet = normalizeSavedFlagList(rawMet)", "rawRevealed = normalizeSavedFlagList(rawRevealed)", "rawParty = parseSavedParty(rawParty)"):
            self.assertIn(token, saved, token)
            self.assertLess(saved.index(token), saved.index("for _, g in ipairs(Roster.all) do"))
        self.assertIn("local function normalizeSavedFlagList(raw)", src)
        self.assertIn("local function parseSavedParty(raw)", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
