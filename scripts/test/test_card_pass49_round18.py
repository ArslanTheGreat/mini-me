"""Pass 49 round 18: 3-digit level and 4-digit count inputs never clip the face stat row."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, text_width


class T(unittest.TestCase):
    def test_face_numbers_grow_safely(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        self.assertGreaterEqual(size, 14)
        helper = src[src.index("local function faceStatLine("):src.index("CardArt.faceStatLine = faceStatLine")]
        self.assertIn("CardArt.fitLineSize(text, 108, { CardArt.LINE_SIZE }, Enum.Font.BuilderSansExtraBold)", helper)
        self.assertNotIn("11, 10", helper)
        self.assertIn("math.max(1, math.min(999", helper)
        self.assertIn("math.max(0, math.min(100", helper)
        for label in ("LV 9 - BOND 100%", "L999 100%", "L100 100%"):
            self.assertLessEqual(text_width(label, size, True), 108.5, label)
        self.assertGreater(text_width("LV 100 - BOND 100%", size, True), 108.0)
        self.assertIn("if level > 999 then level = 999 end", src)
        self.assertIn('string.format("LV %d - BOND %d%%", level, bondPercent)', src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
