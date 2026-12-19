"""Pass 49 round 17: an accented single long word is cut on a UTF-8 boundary and still fits."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, fit_reference, text_width, line_size


class T(unittest.TestCase):
    def test_utf8_long_word_keeps_boundary(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertGreaterEqual(line_size(src), 14)
        self.assertIn("CardArt.cutFaceChars = cutFaceChars", src)
        self.assertIn("return CardArt.fitFaceText(clean, 20, 84, CardArt.NAME_MIN, Enum.Font.BuilderSansBold)", src)
        sample = "Éléonore" * 5
        cut = fit_reference(sample, 20, 84, 13, True)
        cut.encode("utf-8").decode("utf-8")
        self.assertTrue(cut.endswith("..."), cut)
        self.assertLessEqual(len(cut), 23)
        self.assertLessEqual(text_width(cut, 13, True), 84.5)
        self.assertTrue(sample.startswith(cut[:-3]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
