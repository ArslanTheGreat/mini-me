"""Pass 4 round 3: a quiet rank-colour outline around the rank badge sharpens the letter on the rarity strip."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round03(unittest.TestCase):
    def test_rank_badge_edge(self) -> None:
        body = src()
        self.assertIn('\tlocal badgeEdge = Instance.new("UIStroke")', body)
        self.assertIn('\tbadgeEdge.Name = "Badge edge"', body)
        self.assertIn("\tbadgeEdge.Color = rank.colour", body)
        self.assertIn("\tbadgeEdge.Thickness = 1", body)
        self.assertIn("\tbadgeEdge.Transparency = 0.55", body)
        self.assertIn("\tbadgeEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border", body)
        self.assertIn("\tbadgeEdge.Parent = rankBadge", body)
        self.assertLess(body.index("rankBadge.ZIndex = 5"), body.index('local badgeEdge = Instance.new("UIStroke")'))
        self.assertLess(body.index('local badgeEdge = Instance.new("UIStroke")'), body.index("-- 6b. the ability line"))
        self.assertEqual(body.count('"Badge edge"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
