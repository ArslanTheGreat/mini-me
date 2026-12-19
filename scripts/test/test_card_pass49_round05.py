"""Pass 49 round 05: the face stat line uses 14 px and the compact form for 3-digit level and 100% bond."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, text_width


class T(unittest.TestCase):
    def test_face_stat_line_size(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        self.assertGreaterEqual(size, 14)
        helper = src[src.index("local function faceStatLine("):src.index("CardArt.faceStatLine = faceStatLine")]
        self.assertIn("CardArt.fitLineSize(text, 108, { CardArt.LINE_SIZE }, Enum.Font.BuilderSansExtraBold)", helper)
        self.assertNotIn("11, 10", helper)
        self.assertIn("math.max(1, math.min(999", helper)
        self.assertIn("math.max(0, math.min(100", helper)
        self.assertIn('"L%d %d%%"', helper)
        self.assertLessEqual(text_width("LV 9 - BOND 100%", size, True), 108.5)
        self.assertLessEqual(text_width("L999 100%", size, True), 108.5)
        self.assertGreater(text_width("LV 999 - BOND 100%", size, True), 108.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
