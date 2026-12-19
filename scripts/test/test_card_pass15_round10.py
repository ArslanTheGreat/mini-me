"""Pass 15 round 10: the description page rank band gets a bright edge line to read bolder at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round10(unittest.TestCase):
    def test_page_band_edge(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal pageBandEdge = frame(page, "Page band edge", UDim2.fromScale(0.044, 0.04), UDim2.fromScale(0.004, 0.92), Color3.fromRGB(186, 176, 158))\n'
            '\tpageBandEdge.BackgroundTransparency = 0.45\n'
            '\tpageBandEdge.ZIndex = 3'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pageBandFoot.ZIndex = 3'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local titleBar = frame(page, "Page title bar"'))
        self.assertEqual(body.count('"Page band edge"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
