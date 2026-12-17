"""Pass 4 round 13: a thin neutral divider separates the tap page title bar from the ability pill."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round13(unittest.TestCase):
    def test_page_title_divider(self) -> None:
        body = src()
        self.assertIn('\tlocal pageDivider = frame(page, "Page divider", UDim2.fromScale(0.06, 0.178), UDim2.fromScale(0.88, 0.004), FRAME_RIM)', body)
        self.assertIn("\tpageDivider.BackgroundTransparency = 0.45", body)
        self.assertIn("\tpageDivider.ZIndex = 2", body)
        self.assertLess(body.index("pageTitleTop.ZIndex = 2"), body.index('local pageDivider = frame(page, "Page divider"'))
        self.assertLess(body.index('local pageDivider = frame(page, "Page divider"'), body.index('local heading = text(page, "Name"'))
        self.assertEqual(body.count('"Page divider"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
