"""Pass 9 round 16: the tap page rank band gets a quiet cap at its top end."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round16(unittest.TestCase):
    def test_page_band_cap(self) -> None:
        body = src()
        clean = (
            '\tlocal pageBandCap = frame(page, "Page band cap", UDim2.fromScale(0.02, 0.04), UDim2.fromScale(0.025, 0.005), rank.colour)\n'
            '\tpageBandCap.BackgroundTransparency = 0.4\n'
            '\tpageBandCap.ZIndex = 3'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("band.ZIndex = 3"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local pageBandFoot = frame(page, "Page band foot"'))
        self.assertEqual(body.count('"Page band cap"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
