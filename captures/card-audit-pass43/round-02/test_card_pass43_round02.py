"""Pass 43 round 02: CardArt.faceRowsFit validates bounds and overlap at runtime."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import ART, MAP_ART, read, mirror, face_rows


class T(unittest.TestCase):
    def test_face_rows_fit_helper(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("function CardArt.faceRowsFit()", src)
        self.assertIn("CardArt.FACE_ROWS", src)
        self.assertIn("x + w > CardArt.DATA.w or y + h > CardArt.DATA.h", src)
        self.assertIn("local apart = x + w <= ox or ox + ow <= x or y + h <= oy or oy + oh <= y", src)
        self.assertIn("if not apart then\n\t\t\t\t\t\treturn false", src)
        self.assertIn("return true\nend", src)
        rows = face_rows(src)
        self.assertEqual(len(rows), 7)


if __name__ == "__main__":
    unittest.main(verbosity=2)
