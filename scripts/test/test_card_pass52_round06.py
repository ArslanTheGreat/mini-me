"""Pass 52 round 06: the not-met zone hint and tag keep PAPER contrast on the veil after pass 49/51."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, read, mirror, draw_src, contrast, blend, detail_sentence_ok


class T(unittest.TestCase):
    def test_veil_hint_contrast(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        draw = draw_src(art)
        self.assertIn("coverVeil.BackgroundTransparency = 0.35", draw)
        self.assertIn("Enum.Font.BuilderSans, PAPER, zoneName, true)", draw)
        self.assertIn('Enum.Font.BuilderSansBold, PAPER, "NOT MET", true)', draw)
        paper, veil = (252, 248, 238), (12, 10, 14)
        for bg_art in ((255, 255, 255), (230, 225, 210), (186, 176, 158), (18, 16, 14)):
            bg = blend(veil, bg_art, 0.65)
            self.assertGreaterEqual(contrast(paper, bg), 4.5, bg_art)
        self.assertTrue(detail_sentence_ok(art), "locked detail must use the same zone hint")


if __name__ == "__main__":
    unittest.main(verbosity=2)
