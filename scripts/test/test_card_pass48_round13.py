"""Pass 48 round 13: face rarity label uppercases safely and cuts by UTF-8 character."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, read, mirror, roster_rows


class T(unittest.TestCase):
    def test_face_rarity_utf8_safe(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        helper = src[src.index("local function faceRarityLabel(value)"):src.index("CardArt.faceRarityLabel = faceRarityLabel")]
        self.assertIn("CardArt.fitFaceText(clean, 12, 84, CardArt.LINE_SIZE, Enum.Font.BuilderSans)", helper)
        self.assertNotIn("string.sub(clean", helper)
        self.assertNotIn("#clean >", helper)
        for row in roster_rows():
            word = row["rarity"].upper()
            self.assertLessEqual(len(word), 12)
            self.assertEqual(word, word.strip())


if __name__ == "__main__":
    unittest.main(verbosity=2)
