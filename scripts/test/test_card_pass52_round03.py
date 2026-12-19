"""Pass 52 round 03: the old universal 'Meet her in the mine' hint is gone from the card source."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, read, mirror, page_src, detail_sentence_ok


class T(unittest.TestCase):
    def test_no_wrong_mine_placeholder(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertNotIn("Meet her in the mine", art)
        self.assertNotIn("LOCKED_PAGE", art)
        page = page_src(art)
        self.assertIn("local lockedZone = type(g.zoneName) == \"string\"", page)
        self.assertTrue(detail_sentence_ok(art), "locked detail must use the same zone hint")


if __name__ == "__main__":
    unittest.main(verbosity=2)
