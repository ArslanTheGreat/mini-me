"""Pass 9 round 15: the tap page title bar gets a dark base line under the heading before the divider."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round15(unittest.TestCase):
    def test_page_title_base_line(self) -> None:
        body = src()
        clean = (
            '\tlocal pageTitleBase = frame(page, "Page title base", UDim2.fromScale(0.06, 0.164), UDim2.fromScale(0.88, 0.004), FRAME_INK)\n'
            '\tpageTitleBase.BackgroundTransparency = 0.55\n'
            '\tpageTitleBase.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("pageTitleTop.ZIndex = 2"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local pageDivider = frame(page, "Page divider"'))
        self.assertEqual(body.count('"Page title base"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
