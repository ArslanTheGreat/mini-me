"""Pass 45 round 04: the longest real rarity (LUSTROUS) stays readable in the 62 x 13 face row."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, read, mirror, roster_rows, text_width


class T(unittest.TestCase):
    def test_face_rarity_real_longest(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.faceRarityLabel = faceRarityLabel", src)
        helper = src[src.index("local function faceRarityLabel(value)"):src.index("CardArt.faceRarityLabel = faceRarityLabel")]
        self.assertIn("string.upper", helper)
        self.assertIn('faceSafeField(value, "ROUGH")', helper)
        draw = src[src.index("function CardArt.draw("):src.index("-- ---------------------------------------------------------------- the tap page")]
        self.assertIn("heroRarity.Text = CardArt.faceRarityLabel(word)", draw)
        words = sorted({r["rarity"].upper() for r in roster_rows()}, key=len, reverse=True)
        self.assertIn("LUSTROUS", words)
        for word in words:
            self.assertLessEqual(len(word), 12)
            self.assertLessEqual(text_width(word, 10, False), 62.0, word)


if __name__ == "__main__":
    unittest.main(verbosity=2)
