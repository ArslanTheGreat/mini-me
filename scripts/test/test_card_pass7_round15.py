"""Pass 7 round 15: the card rank badge gets a solid dark plate and a 2 px corner."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass7Round15(unittest.TestCase):
    def test_rank_badge_plate(self) -> None:
        body = src()
        clean = (
            "\trankBadge.BackgroundColor3 = TITLE_BAR_INK\n"
            "\trankBadge.BackgroundTransparency = 0\n"
            "\tlocal rankBadgeCorner = Instance.new(\"UICorner\")\n"
            "\trankBadgeCorner.CornerRadius = UDim.new(0, 2)\n"
            "\trankBadgeCorner.Parent = rankBadge"
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("rankBadge.ZIndex = 5"), body.index(clean))
        self.assertLess(body.index(clean), body.index("\tif #rank.rank > 1 then\n\t\trankBadge.TextSize = 10\n\tend"))
        self.assertEqual(body.count("rankBadgeCorner.CornerRadius = UDim.new(0, 2)"), 1)
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
