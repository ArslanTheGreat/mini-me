"""Pass 59 round 14: saved card maps keep only girls the current roster still has."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_unknown_saved_girls_dropped(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        norm = normalizer_src(src)
        self.assertIn("local function knownCardId(id)", norm)
        self.assertIn("if Roster.byId[mapped] then", norm)
        self.assertIn("for _, g in ipairs(Roster.all) do", norm)
        rows = roster_rows()
        self.assertNotIn("ghost", {r["id"] for r in rows})
        self.assertIn("met[g.id] = rawMet[g.id] == true", saved_src(src))

if __name__ == "__main__":
    unittest.main(verbosity=2)
