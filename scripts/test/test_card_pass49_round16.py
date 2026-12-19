"""Pass 49 round 16: a single long detail name fits the 320 px heading width with '...'."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, fit_reference, text_width, page_metrics


class T(unittest.TestCase):
    def test_single_long_page_name(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("return CardArt.fitFaceText(clean, 26, 219, 16, Enum.Font.BuilderSansBold)", src)
        page_w, _ = page_metrics(320)
        sample = "Maximilianalexandrinaunbreakable"
        cut = fit_reference(sample, 26, 219, 16, True)
        self.assertTrue(cut.endswith("..."), cut)
        self.assertLessEqual(len(cut), 29)
        self.assertLessEqual(text_width(cut, 16, True), page_w * 0.82 + 0.5)
        self.assertLessEqual(text_width(cut, 16, True), 219.5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
