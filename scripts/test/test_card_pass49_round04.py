"""Pass 49 round 04: the rarity row fits the widest tier word at 14 px and never shrinks below it."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, rect, text_width


class T(unittest.TestCase):
    def test_rarity_row_width(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        self.assertGreaterEqual(size, 14)
        rarity = rect(src, "HERO_RARITY")
        self.assertGreaterEqual(rarity[2], 84)
        widest = max(("ROUGH", "POLISHED", "LUSTROUS", "RADIANT", "PRISM"), key=lambda w: text_width(w, size, False))
        self.assertLessEqual(text_width(widest, size, False), rarity[2] + 0.5, widest)
        draw = src[src.index("function CardArt.draw("):src.index("function CardArt.page(")]
        self.assertIn("heroRarity.Text = CardArt.faceRarityLabel(word)", draw)
        self.assertIn("heroRarity.TextSize = CardArt.fitLineSize(word, 84, { CardArt.LINE_SIZE }, Enum.Font.BuilderSans)", draw)
        self.assertIn("CardArt.fitFaceText(clean, 12, 84, CardArt.LINE_SIZE, Enum.Font.BuilderSans)", src)
        self.assertNotIn("{ CardArt.LINE_SIZE, 11, 10 }", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
