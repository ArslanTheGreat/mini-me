"""Pass 15 round 6: the rarity strip gets a bright base rail so both edges of the strip read bold."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round06(unittest.TestCase):
    def test_rarity_base_rail(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal rarityBaseRail = frame(root, "Rarity base rail", UDim2.fromOffset(7, 103), UDim2.fromOffset(82, 1), Color3.fromRGB(186, 176, 158))\n'
            '\trarityBaseRail.BackgroundTransparency = 0.45\n'
            '\trarityBaseRail.ZIndex = 5'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('rarityTopRail.ZIndex = 4'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2c. the framed text box'))
        self.assertEqual(body.count('"Rarity base rail"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
