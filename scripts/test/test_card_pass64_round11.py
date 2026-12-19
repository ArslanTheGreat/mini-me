"""Target 1 and 2 fallback drawn portrait is built before any picture and uses all 43 roster rows."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_drawn_portrait_before_picture_all_43(self) -> None:
        art = read(ART)
        doc = report_text(self)
        draw = between(art, "function CardArt.draw(", "-- ---------------------------------------------------------------- the tap page")
        self.assertLess(draw.index("portrait(art, g)"), draw.index("if CardArt.hasPicture(g) then"))
        self.assertLess(draw.index("heroPortrait(hero, g)"), draw.index('picture.Name = "Hero picture"'))
        self.assertIn('root:SetAttribute("ArtMode", CardArt.artMode(g))', draw)
        self.assertIn("g.hairColour or g.hair", art)
        self.assertIn("g.skinColour or g.skin", art)
        self.assertIn("g.eyeColour or Color3.fromRGB(34, 28, 30)", art)
        self.assertIn("clothOf(g)", art)
        self.assertEqual(len(colour_ids()), 43)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        self.assertEqual({r["id"] for r in rows}, colour_ids())
        girls = report_girls(doc)
        for row in rows:
            self.assertIn("drawn fallback", girls[row["id"]])
        self.assertIn("drawn portrait", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
