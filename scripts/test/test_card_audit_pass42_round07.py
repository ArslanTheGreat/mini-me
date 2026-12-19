"""Card audit pass 42 round 07: detail card scales to both widths and the scale fit guards bad values."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import ART, CARDS, read, detail_metrics, num


class T(unittest.TestCase):
    def test_detail_card_scale_fit_guard_both_widths(self) -> None:
        art = read(ART)
        block = art[art.index("local function fit()"):art.index("\tfit()\n")]
        self.assertIn("scale.Scale = math.max(1, math.min(slot.X / CardArt.W, slot.Y / CardArt.H))", block)
        guard = ("local scaleValue = scale.Scale\n"
                 "\t\tif scaleValue ~= scaleValue or scaleValue == math.huge or scaleValue < 1 then\n"
                 "\t\t\tscale.Scale = 1\n\t\tend")
        self.assertIn(guard, block)
        self.assertLess(block.index("scale.Scale = math.max(1, math.min(slot.X / CardArt.W, slot.Y / CardArt.H))"),
                        block.index(guard))
        cards = read(CARDS)
        self.assertIn("detailCard.Size = UDim2.fromOffset(m.cardW, m.cardH)", cards)
        self.assertIn("detailPage.Size = UDim2.fromOffset(m.innerW, m.pageH)", cards)
        for view_w, view_h in ((320, 480), (1920, 1080)):
            m = detail_metrics(cards, view_w, view_h)
            scale = max(1.0, min(m["cardW"] / num(art, "W"), m["cardH"] / num(art, "H")))
            with self.subTest(view=view_w):
                self.assertGreater(scale, 1.0)
                self.assertAlmostEqual(scale * num(art, "W"), m["cardW"], delta=0.6)
                self.assertAlmostEqual(scale * num(art, "H"), m["cardH"], delta=0.6)
                self.assertGreaterEqual(m["pageH"], 280)
                self.assertLessEqual(m["pageH"], 360)


if __name__ == "__main__":
    unittest.main(verbosity=2)
