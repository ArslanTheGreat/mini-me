"""Pass 15 round 2: the card face frame gets 2 px stone side rails to build a bold layered frame."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round02(unittest.TestCase):
    def test_frame_rails(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal frameRailLeft = frame(root, "Frame rail left", UDim2.fromOffset(3, 15), UDim2.fromOffset(2, 110), Color3.fromRGB(186, 176, 158))\n'
            '\tframeRailLeft.BackgroundTransparency = 0.65\n'
            '\tframeRailLeft.ZIndex = 2\n'
            '\tlocal frameRailRight = frame(root, "Frame rail right", UDim2.fromOffset(91, 15), UDim2.fromOffset(2, 110), Color3.fromRGB(186, 176, 158))\n'
            '\tframeRailRight.BackgroundTransparency = 0.65\n'
            '\tframeRailRight.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('"Frame bracket"'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2d. one static 1 px shine line'))
        self.assertEqual(body.count('"Frame rail left"'), 1)
        self.assertEqual(body.count('"Frame rail right"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
