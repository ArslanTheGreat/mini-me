"""Pass 15 round 18: the page title bar gets a quiet rarity colour tick beside the name."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round18(unittest.TestCase):
    def test_page_title_accent(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal pageTitleAccent = frame(page, "Page title accent", UDim2.fromScale(0.073, 0.055), UDim2.fromScale(0.006, 0.10), rank.colour)\n'
            '\tpageTitleAccent.BackgroundTransparency = 0.35\n'
            '\tpageTitleAccent.ZIndex = 3'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pageTitleLip.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local pageDivider = frame(page, "Page divider"'))
        self.assertEqual(body.count('"Page title accent"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
