"""Pass 5 round 3: the two-letter SS rank wears a smaller size so it fits the 14 px badge."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass5Round03(unittest.TestCase):
    def test_double_letter_rank_size(self) -> None:
        body = src()
        clean = "\tif #rank.rank > 1 then\n\t\trankBadge.TextSize = 10\n\tend"
        self.assertIn(clean, body)
        self.assertLess(body.index("rankBadge.ZIndex = 5"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local badgeEdge = Instance.new("UIStroke")'))
        self.assertEqual(body.count("rankBadge.TextSize"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
