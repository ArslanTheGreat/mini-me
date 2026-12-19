"""Pass 15 round 4: the rank band gets a bright stone lip so the rarity edge reads bolder at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round04(unittest.TestCase):
    def test_band_lip(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal bandLip = frame(root, "Band lip", UDim2.fromOffset(8, 6), UDim2.fromOffset(1, 128), Color3.fromRGB(186, 176, 158))\n'
            '\tbandLip.BackgroundTransparency = 0.4\n'
            '\tbandLip.ZIndex = 4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('bandRule.ZIndex = 3'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 4. the shape token'))
        self.assertEqual(body.count('"Band lip"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
