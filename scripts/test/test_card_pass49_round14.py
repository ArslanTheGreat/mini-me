"""Pass 49 round 14: a single long name word is cut by UTF-8 character and width with '...' on the face."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, fit_reference, text_width


class T(unittest.TestCase):
    def test_single_long_name_word(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.fitFaceText = fitFaceText", src)
        helper = src[src.index("local function fitFaceText("):src.index("CardArt.fitFaceText = fitFaceText")]
        for token in ("cutFaceChars(value, limit)", "utf8.len(value)", "TextService:GetTextSize", "width + 0.5", '"..."'):
            self.assertIn(token, helper, token)
        self.assertIn("return CardArt.fitFaceText(clean, 20, 84, CardArt.NAME_MIN, Enum.Font.BuilderSansBold)", src)
        sample = "Alexandrinaunbreakable"
        cut = fit_reference(sample, 20, 84, 13, True)
        self.assertTrue(cut.endswith("..."), cut)
        self.assertLessEqual(len(cut), 23)
        self.assertLessEqual(text_width(cut, 13, True), 84.5)
        self.assertTrue(sample.startswith(cut[:-3]))
        self.assertGreaterEqual(line_size(src), 14)


if __name__ == "__main__":
    unittest.main(verbosity=2)
