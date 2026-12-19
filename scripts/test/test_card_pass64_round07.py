"""Target 2 drawn fallback carries the right name for every one of the 43 girls."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_drawn_fallback_names_43(self) -> None:
        art = read(ART)
        doc = report_text(self)
        draw = between(art, "function CardArt.draw(", "-- ---------------------------------------------------------------- the tap page")
        self.assertIn('root:SetAttribute("ArtMode", CardArt.artMode(g))', draw)
        self.assertIn('local displayName = type(g.name) == "string" and g.name or tostring(g.name or "")', draw)
        self.assertIn('local heroName = line(data, "Hero name"', draw)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        self.assertEqual(len({r["name"] for r in rows}), 43)
        girls = report_girls(doc)
        for row in rows:
            self.assertTrue(girls[row["id"]].startswith(row["name"] + " | "), row["id"])
        self.assertIn("right name", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
