"""Target 2 drawn fallback carries the right family and family colour for all 43 girls."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_drawn_fallback_family_43(self) -> None:
        art = read(ART)
        doc = report_text(self)
        fams = family_colours()
        crests = family_crests()
        self.assertEqual(set(fams), {"Ember", "Tide", "Verdant", "Gale", "Umbra", "Radiant"})
        self.assertEqual(set(crests), set(fams))
        self.assertIn("crest(art, g.crest, g.familyColour, 0.14)", art)
        self.assertIn('string.format("%s  -  %s  -  %s", familyText, roleText, rarityLabel)', art)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        girls = report_girls(doc)
        for row in rows:
            line = girls[row["id"]]
            self.assertIn("| " + row["family"] + " |", line)
            self.assertIn("family colour " + expected_family_colour(row["family"]), line)
        self.assertIn("right family", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
