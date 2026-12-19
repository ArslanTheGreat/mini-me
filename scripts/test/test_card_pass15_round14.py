"""Pass 15 round 14: the page top edge gets a bright stone lip so the page frame reads bolder at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round14(unittest.TestCase):
    def test_page_top_lip(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal pageTopLip = frame(page, "Page top lip", UDim2.fromScale(0.06, 0.026), UDim2.fromScale(0.88, 0.004), Color3.fromRGB(186, 176, 158))\n'
            '\tpageTopLip.BackgroundTransparency = 0.5\n'
            '\tpageTopLip.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pageCorner.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local band = frame(page, "Page band"'))
        self.assertEqual(body.count('"Page top lip"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
