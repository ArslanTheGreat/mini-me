"""Pass 5 round 4: a quiet dark stroke keeps the rank letter crisp on its rank-colour badge at phone scale."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass5Round04(unittest.TestCase):
    def test_rank_badge_text_stroke(self) -> None:
        body = src()
        clean = "\trankBadge.TextStrokeColor3 = TITLE_BAR_INK\n\trankBadge.TextStrokeTransparency = 0.65"
        self.assertIn(clean, body)
        self.assertLess(body.index("\tbadgeEdge.Parent = rankBadge"), body.index(clean))
        self.assertLess(body.index(clean), body.index("\t-- 6b. the ability line"))
        self.assertEqual(body.count("rankBadge.TextStrokeColor3"), 1)
        self.assertEqual(body.count("rankBadge.TextStrokeTransparency"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
