"""Pass 52 round 10: openDetail passes met state to both draw and page and uses the locked title."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, detail_sentence_ok


class T(unittest.TestCase):
    def test_open_detail_locked_path(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("CardArt.draw(detailCard, row, { met = girl.met, bond = bondValue, count = girl.level })", client)
        self.assertIn("CardArt.page(detailPage, row, { met = girl.met, bond = bondValue, count = girl.level })", client)
        self.assertIn("if not girl.met then\n\t\tdetailTitle.Text = CardArt.LOCKED_TITLE\n\tend", client)
        self.assertTrue(detail_sentence_ok(art), "locked detail must use the same zone hint")


if __name__ == "__main__":
    unittest.main(verbosity=2)
