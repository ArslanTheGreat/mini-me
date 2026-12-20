"""contract file names match Roster artPathFor and CardArt path"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round05(self) -> None:
        doc = contract_text(self)
        roster = read(ROSTER)
        art = read(CARDART)
        self.assertIn('Roster.ART_DIR = "assets/card-art"', roster)
        self.assertIn('return Roster.ART_DIR .. "/" .. id .. ".jpg"', roster)
        self.assertIn('return "assets/card-art/" .. id .. ".jpg"', art)
        rows = contract_rows(doc)
        for girl in roster_ids():
            full = rows[girl][2] + rows[girl][1]
            self.assertEqual(full, f"projects/hidden-gems-beta/assets/card-art/{girl}.jpg")
            self.assertIn(f"assets/card-art/{girl}.jpg", full)


if __name__ == "__main__":
    unittest.main(verbosity=2)
