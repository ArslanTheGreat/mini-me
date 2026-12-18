"""Pass 15 round 9: the description page title bar gets a bright stone lip for a richer bevel."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round09(unittest.TestCase):
    def test_page_title_lip(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal pageTitleLip = frame(page, "Page title lip", UDim2.fromScale(0.066, 0.150), UDim2.fromScale(0.868, 0.008), Color3.fromRGB(186, 176, 158))\n'
            '\tpageTitleLip.BackgroundTransparency = 0.5\n'
            '\tpageTitleLip.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pageTitleEnd.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local pageDivider = frame(page, "Page divider"'))
        self.assertEqual(body.count('"Page title lip"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
