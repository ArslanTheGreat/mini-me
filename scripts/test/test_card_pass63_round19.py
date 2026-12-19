"""Pass 63 round 19: bad art leaves the drawn portrait and the full title, never a blank card."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_drawn_portrait_and_full_title_survive_bad_art(self) -> None:
        art = read(ART)
        draw = between(art, "function CardArt.draw(", "-- ---------------------------------------------------------------- the tap page")
        self.assertLess(draw.index("portrait(art, g)"), draw.index("if CardArt.hasPicture(g) then"))
        self.assertLess(draw.index("heroPortrait(hero, g)"), draw.index('picture.Name = "Hero picture"'))
        self.assertIn("CardArt.NAME_FALLBACK = 12", art)
        self.assertIn("CardArt.watchPicture(picture)", draw)
        self.assertIn("heroName.Text = displayName", draw)
        self.assertNotIn("Enum.ScaleType.Stretch", art)
        self.assertNotIn("error(", between(art, "local function hideBrokenPicture(picture)", "CardArt.watchPicture = watchPicture"))
        doc = report_text(self)
        self.assertIn("full title shown", doc)
        self.assertIn("no blank card", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
