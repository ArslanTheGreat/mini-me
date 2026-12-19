"""Pass 13 round 8: the description page title bar gets a quiet right end cap."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass13Round08(unittest.TestCase):
    def test_page_title_end(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal pageTitleEnd = frame(page, "Page title end", UDim2.fromScale(0.934, 0.05), UDim2.fromScale(0.004, 0.11), FRAME_INK)\n'
            '\tpageTitleEnd.BackgroundTransparency = 0.5\n'
            '\tpageTitleEnd.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pageTitleStart.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local pageDivider = frame(page, "Page divider"'))
        self.assertEqual(body.count('"Page title end"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
