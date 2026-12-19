"""Pass 59 round 13: an old array-shaped revealed list migrates through the same flag normalizer."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_revealed_array_migrates(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn("rawRevealed = normalizeSavedFlagList(rawRevealed)", saved_src(src))
        norm = normalizer_src(src)
        self.assertIn("for _, g in ipairs(Roster.all) do", norm)
        self.assertIn("if raw[g.id] == true then", norm)
        self.assertIn("for _, value in ipairs(raw) do", norm)

if __name__ == "__main__":
    unittest.main(verbosity=2)
