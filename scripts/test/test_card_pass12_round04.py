"""Pass 12 round 4: the tap page title bar gets a left start cap."""

from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass12Round04(unittest.TestCase):
    def test_page_title_start_cap(self) -> None:
        body = src(ART)
        clean = '\tlocal pageTitleStart = frame(page, "Page title start", UDim2.fromScale(0.06, 0.04), UDim2.fromScale(0.004, 0.13), FRAME_RIM)\n\tpageTitleStart.BackgroundTransparency = 0.6\n\tpageTitleStart.ZIndex = 2'
        self.assertIn(clean, body)
        self.assertLess(body.index('\tpageTitleBase.ZIndex = 2\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tlocal pageDivider = frame(page, "Page divider",'))
        self.assertEqual(body.count('Page title start'), 1)
        self.assertEqual(ART.read_text(encoding='utf-8'), MAP_ART.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
