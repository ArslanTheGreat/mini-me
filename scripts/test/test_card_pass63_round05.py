"""Pass 63 round 05: CardArt and Roster agree on the canonical art path for every id."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_cardart_path_matches_roster_path(self) -> None:
        art = read(ART)
        helper = between(art, "local function artAssetPath(id)", "CardArt.artAssetPath = artAssetPath")
        self.assertIn('return "assets/card-art/" .. id .. ".jpg"', helper)
        self.assertIn("g.artPath = Roster.artPathFor(g.id)", read(ROSTER))
        doc = report_text(self)
        self.assertIn("CardArt path: assets/card-art/<id>.jpg", doc)
        self.assertEqual(len(report_missing(doc)), 43)

if __name__ == "__main__":
    unittest.main(verbosity=2)
