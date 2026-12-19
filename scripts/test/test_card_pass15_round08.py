"""Pass 15 round 8: the card face text box gets a 2 px stone rail beside the ability and stat rows."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round08(unittest.TestCase):
    def test_text_box_rail(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal textBoxRail = frame(root, "Text box rail", UDim2.fromOffset(7, 110), UDim2.fromOffset(2, 20), Color3.fromRGB(186, 176, 158))\n'
            '\ttextBoxRail.BackgroundTransparency = 0.5\n'
            '\ttextBoxRail.ZIndex = 4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('textBoxSide.ZIndex = 4'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local textRule = frame(root, "Text rule"'))
        self.assertEqual(body.count('"Text box rail"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
