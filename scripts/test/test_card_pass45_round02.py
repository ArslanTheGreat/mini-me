"""Pass 45 round 02: the longest real girl names fit the 84 x 32 face name row at 13 px."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, read, mirror, roster_rows, text_width, wrap_lines


class T(unittest.TestCase):
    def test_face_name_real_longest(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.faceNameText = faceNameText", src)
        helper = src[src.index("local function faceNameText(value)"):src.index("CardArt.faceNameText = faceNameText")]
        self.assertIn('faceSafeField(value, "?")', helper)
        self.assertIn("faceSafeField", helper)
        draw = src[src.index("function CardArt.draw("):src.index("-- ---------------------------------------------------------------- the tap page")]
        self.assertIn("heroName.Text = CardArt.faceNameText(displayName)", draw)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        names = sorted((r["name"] for r in rows), key=len, reverse=True)
        self.assertEqual(names[0], "Rook Halloway")
        for name in names:
            self.assertLessEqual(len(name), 20)
            for word in name.split():
                self.assertLessEqual(text_width(word, 13, True), 84.0, name)
            lines = wrap_lines(name, 84.0, 13, True)
            self.assertLessEqual(len(lines), 2, name)
            self.assertLessEqual(len(lines) * 13 * 1.2, 32.0, name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
