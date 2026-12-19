"""Pass 15 round 17: the top frame edge gets a bright stone lip between the corner brackets."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round17(unittest.TestCase):
    def test_frame_top_lip(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal frameTopLip = frame(root, "Frame top lip", UDim2.fromOffset(15, 4), UDim2.fromOffset(66, 1), Color3.fromRGB(186, 176, 158))\n'
            '\tframeTopLip.BackgroundTransparency = 0.5\n'
            '\tframeTopLip.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('frameRailRight.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2d. one static 1 px shine line'))
        self.assertEqual(body.count('"Frame top lip"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
