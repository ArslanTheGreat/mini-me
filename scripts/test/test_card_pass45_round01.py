"""Pass 45 round 01: face ability shows a real, readable short label for the longest ability."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, read, mirror, roster_rows, text_width


class T(unittest.TestCase):
    def test_face_ability_label_real_data(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.faceAbilityLabel = faceAbilityLabel", src)
        helper = src[src.index("local function faceAbilityLabel(value)"):src.index("CardArt.faceAbilityLabel = faceAbilityLabel")]
        self.assertIn('faceSafeField(value, "Ability")', helper)
        self.assertIn("string.find(clean, \":\")", helper)
        draw = src[src.index("function CardArt.draw("):src.index("-- ---------------------------------------------------------------- the tap page")]
        self.assertIn("heroAbility.Text = CardArt.faceAbilityLabel(attackName)", draw)
        self.assertIn("heroAbility.TextSize = CardArt.LINE_SIZE", draw)
        longest = max(roster_rows(), key=lambda r: len(r["ability"]))["ability"]
        label = longest.split(":")[0].strip()
        self.assertLessEqual(len(label), 18)
        self.assertLessEqual(text_width(label, 12, True), 108, label)


if __name__ == "__main__":
    unittest.main(verbosity=2)
