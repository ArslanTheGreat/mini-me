"""Pass 4 round 12: the tap page rank band gets a short foot that closes its bottom edge."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round12(unittest.TestCase):
    def test_page_band_foot(self) -> None:
        body = src()
        self.assertIn('\tlocal pageBandFoot = frame(page, "Page band foot", UDim2.fromScale(0.02, 0.955), UDim2.fromScale(0.025, 0.005), rank.colour)', body)
        self.assertIn("\tpageBandFoot.BackgroundTransparency = 0.4", body)
        self.assertIn("\tpageBandFoot.ZIndex = 3", body)
        self.assertLess(body.index("band.ZIndex = 3"), body.index('local pageBandFoot = frame(page, "Page band foot"'))
        self.assertLess(body.index('local pageBandFoot = frame(page, "Page band foot"'), body.index('local titleBar = frame(page, "Page title bar"'))
        self.assertEqual(body.count('"Page band foot"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
