"""Pass 14 round 9: the card face text box gets a quiet inner left tick beside the ability and stat rows."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass14Round09(unittest.TestCase):
    def test_text_box_side(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal textBoxSide = frame(root, "Text box side", UDim2.fromOffset(8, 108), UDim2.fromOffset(1, 24), FRAME_RIM)\n'
            '\ttextBoxSide.BackgroundTransparency = 0.55\n'
            '\ttextBoxSide.ZIndex = 4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('textBoxEdge.Parent = textBox'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local textRule = frame(root, "Text rule"'))
        self.assertEqual(body.count('"Text box side"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
