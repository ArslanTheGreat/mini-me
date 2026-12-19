"""Pass 15 round 5: the rarity strip gets a bright top rail so the strip reads as a bolder panel."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round05(unittest.TestCase):
    def test_rarity_top_rail(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal rarityTopRail = frame(root, "Rarity top rail", UDim2.fromOffset(7, 92), UDim2.fromOffset(82, 1), Color3.fromRGB(186, 176, 158))\n'
            '\trarityTopRail.BackgroundTransparency = 0.55\n'
            '\trarityTopRail.ZIndex = 4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('rarityEnd.ZIndex = 4'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2c. the framed text box'))
        self.assertEqual(body.count('"Rarity top rail"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
