"""Pass 8 round 3: the card rank plate gets a quiet top highlight line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass8Round03(unittest.TestCase):
    def test_badge_top_line(self) -> None:
        body = src()
        clean = (
            '\tlocal badgeTop = frame(rankBadge, "Badge top", UDim2.fromOffset(1, 1), UDim2.fromOffset(12, 1), TITLE_HIGHLIGHT_INK)\n'
            '\tbadgeTop.BackgroundTransparency = 0.35\n'
            '\tbadgeTop.ZIndex = 6'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("rankBadgeCorner.Parent = rankBadge"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local badgeEdge = Instance.new("UIStroke")'))
        self.assertEqual(body.count('"Badge top"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
