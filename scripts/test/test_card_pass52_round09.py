"""Pass 52 round 09: locked placeholders stay generic and the detail title carries no hidden name."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, page_src, detail_sentence_ok


class T(unittest.TestCase):
    def test_locked_placeholders_and_title(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        for token in (
            'CardArt.LOCKED_NAME = "? ? ?"',
            'CardArt.LOCKED_ABILITY = "? ? ?"',
            'CardArt.LOCKED_STATS = "LOCKED"',
            'CardArt.LOCKED_TITLE = "CARD - NOT MET"',
        ):
            self.assertIn(token, art, token)
        page = page_src(art)
        self.assertNotIn("LOCKED_PAGE", page)
        self.assertIn("sentence.Text = lockedZone", page)
        self.assertIn("if not girl.met then\n\t\tdetailTitle.Text = CardArt.LOCKED_TITLE\n\tend", client)
        self.assertTrue(detail_sentence_ok(art))


if __name__ == "__main__":
    unittest.main(verbosity=2)
