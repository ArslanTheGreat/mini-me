"""Pass 49 round 08: the not-met location and tag use PAPER on a darker veil for strong contrast."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, contrast, blend


class T(unittest.TestCase):
    def test_cover_contrast(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        draw = src[src.index("function CardArt.draw("):src.index("function CardArt.page(")]
        self.assertIn("coverVeil.BackgroundTransparency = 0.35", draw)
        self.assertIn("Enum.Font.BuilderSans, PAPER, zoneName, true)", draw)
        self.assertIn('Enum.Font.BuilderSansBold, PAPER, "NOT MET", true)', draw)
        paper = (252, 248, 238)
        veil = (12, 10, 14)
        for art in ((255, 255, 255), (230, 225, 210), (186, 176, 158), (18, 16, 14)):
            bg = blend(veil, art, 0.65)
            self.assertGreaterEqual(contrast(paper, bg), 4.5, art)


if __name__ == "__main__":
    unittest.main(verbosity=2)
