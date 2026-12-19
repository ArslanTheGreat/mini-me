"""Pass 63 round 15: Roster exposes the starter id and GirlCards uses the same mica starter."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_starter_single_source(self) -> None:
        roster = read(ROSTER)
        self.assertIn('Roster.STARTER = "mica"', roster)
        self.assertIn("g.starter = (g.id == Roster.STARTER)", roster)
        server = read(SERVER)
        self.assertIn('local STARTER = "mica"', server)
        self.assertIn("met[STARTER] = true", server)
        rows = roster_rows()
        self.assertIn("mica", [r["id"] for r in rows])
        mica = next(r for r in rows if r["id"] == "mica")
        self.assertEqual((mica["name"], mica["family"], mica["rarity"]), ("Mica Vale", "Verdant", "Rough"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
