"""Pass 49 round 15: a single long ability word fits the 108 px face row at 14 px with '...'."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, fit_reference, text_width


class T(unittest.TestCase):
    def test_single_long_ability_word(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        self.assertGreaterEqual(size, 14)
        helper = src[src.index("local function faceAbilityLabel("):src.index("CardArt.faceAbilityLabel = faceAbilityLabel")]
        self.assertIn("CardArt.fitFaceText(head, 18, 108, CardArt.LINE_SIZE, Enum.Font.BuilderSansBold)", helper)
        self.assertIn("CardArt.fitFaceText(clean, 18, 108, CardArt.LINE_SIZE, Enum.Font.BuilderSansBold)", helper)
        sample = "Thunderstoneunbreakable: breaks the seam."
        head = sample.split(":")[0].strip()
        cut = fit_reference(head, 18, 108, size, True)
        self.assertTrue(cut.endswith("..."), cut)
        self.assertLessEqual(len(cut), 21)
        self.assertLessEqual(text_width(cut, size, True), 108.5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
