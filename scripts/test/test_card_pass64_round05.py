"""Target 1 all 43 art files are missing and the fallback path handles every card."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_all_43_art_missing_fallback(self) -> None:
        doc = report_text(self)
        rows = roster_rows()
        missing = missing_art_paths()
        self.assertEqual(len(rows), 43)
        self.assertEqual(len(missing), 43)
        self.assertEqual(set(missing), {f"assets/card-art/{r['id']}.jpg" for r in rows})
        self.assertEqual(report_missing(doc), missing)
        self.assertEqual(list((ROOT / "projects" / "hidden-gems-beta" / "assets" / "card-art").glob("*.jpg")), [])
        art = read(ART)
        draw = between(art, "function CardArt.draw(", "-- ---------------------------------------------------------------- the tap page")
        self.assertIn('root:SetAttribute("ArtMode", CardArt.artMode(g))', draw)
        self.assertIn('if CardArt.hasPicture(g) then', draw)
        self.assertLess(draw.index("portrait(art, g)"), draw.index('if CardArt.hasPicture(g) then'))
        self.assertLess(draw.index("heroPortrait(hero, g)"), draw.index('picture.Name = "Hero picture"'))
        mode = art[art.index("function CardArt.artMode(g)"):]
        self.assertIn('return "drawn"', mode[:300])

if __name__ == "__main__":
    unittest.main(verbosity=2)
