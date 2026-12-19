"""Pass 63 round 14: colour, card art and tree route tables cover only roster girls and all of them."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_other_girl_tables_match_roster(self) -> None:
        m = data_mismatches()
        for key in ("colour_extra", "colour_missing", "art_extra", "art_missing", "tree_extra"):
            self.assertEqual(m[key], [], key)
        expected_tree_missing = sorted(r["id"] for r in roster_rows() if r["zone"] != "tree")
        self.assertEqual(m["tree_missing"], expected_tree_missing)
        doc = report_text(self)
        self.assertIn("COLOURS 43/43, CardArt.ART 43/43, TreeRoute 6/6, CardArtIds 22/22 subset.", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
