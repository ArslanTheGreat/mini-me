"""Pass 13 round 7: the description page title bar gets a quiet left start cap."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass13Round07(unittest.TestCase):
    def test_page_title_start(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal pageTitleStart = frame(page, "Page title start", UDim2.fromScale(0.066, 0.05), UDim2.fromScale(0.004, 0.11), FRAME_RIM)\n'
            '\tpageTitleStart.BackgroundTransparency = 0.6\n'
            '\tpageTitleStart.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pageTitleBase.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local pageDivider = frame(page, "Page divider"'))
        self.assertEqual(body.count('"Page title start"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
