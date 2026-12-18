"""Pass 15 round 12: the page stat strip gets a bright lower lip so the strip reads as a bolder panel."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round12(unittest.TestCase):
    def test_page_stat_lip(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal statLip = frame(statStrip, "Page stat lip", UDim2.fromScale(0.04, 0.74), UDim2.fromScale(0.92, 0.08), Color3.fromRGB(186, 176, 158))\n'
            '\tstatLip.BackgroundTransparency = 0.55\n'
            '\tstatLip.ZIndex = 3'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('statSide.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local facts = text(page, "Facts"'))
        self.assertEqual(body.count('"Page stat lip"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
