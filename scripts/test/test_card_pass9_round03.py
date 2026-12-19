"""Pass 9 round 3: the card rank badge gets a dark lower line inside the plate."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round03(unittest.TestCase):
    def test_badge_foot(self) -> None:
        body = src()
        clean = (
            '\tlocal badgeFoot = frame(rankBadge, "Badge foot", UDim2.fromOffset(1, 12), UDim2.fromOffset(12, 1), FRAME_INK)\n'
            '\tbadgeFoot.BackgroundTransparency = 0.55\n'
            '\tbadgeFoot.ZIndex = 6'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("badgeTop.ZIndex = 6"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local badgeEdge = Instance.new("UIStroke")'))
        self.assertEqual(body.count('"Badge foot"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
