"""Pass 62 round 19: the locked detail title and page still redact the hidden girl's name."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_locked_title_and_heading_redacted(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn('CardArt.LOCKED_TITLE = "CARD - NOT MET"', art)
        self.assertIn("if not girl.met then\n\t\tdetailTitle.Text = CardArt.LOCKED_TITLE\n\tend", client)
        draw = draw_src(art)
        self.assertIn("hero.Visible = false", locked_face_src(art))
        page = page_src(art)
        self.assertIn('heading.Text = "NOT MET"', page)
        self.assertIn("sentence.Text = lockedZone", page)

if __name__ == "__main__":
    unittest.main(verbosity=2)
