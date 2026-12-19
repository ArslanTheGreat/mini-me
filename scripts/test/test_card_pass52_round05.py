"""Pass 52 round 05: every zone hint fits the not-met veil at 320 px width."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, read, mirror, draw_src, zone_hints, text_width, detail_sentence_ok


class T(unittest.TestCase):
    def test_zone_hints_fit_veil_at_320(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        draw = draw_src(art)
        self.assertIn('line(coverVeil, "Redesign where", 0, 42, CardArt.W, 18, CardArt.LINE_SIZE,', draw)
        self.assertIn("Enum.Font.BuilderSans, PAPER, zoneName, true)", draw)
        self.assertIn("CardArt.LINE_SIZE = 14", art)
        for hint in zone_hints().values():
            self.assertLessEqual(text_width(hint, 14), 132 - 10, hint)
        self.assertTrue(detail_sentence_ok(art), "locked detail must use the same zone hint")


if __name__ == "__main__":
    unittest.main(verbosity=2)
