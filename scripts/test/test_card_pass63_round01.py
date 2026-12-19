"""Pass 63 round 01: every roster girl carries her artPath, derived by one helper."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_every_row_gets_art_path(self) -> None:
        src = read(ROSTER)
        self.assertIn('Roster.ART_DIR = "assets/card-art"', src)
        self.assertIn("function Roster.artPathFor(id)", src)
        self.assertIn('return Roster.ART_DIR .. "/" .. id .. ".jpg"', src)
        self.assertIn("g.artPath = Roster.artPathFor(g.id)", src)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        self.assertEqual(len({r["id"] for r in rows}), 43)

if __name__ == "__main__":
    unittest.main(verbosity=2)
