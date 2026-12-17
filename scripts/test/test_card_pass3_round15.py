"""Pass 3 round 15: a 1 px rank divider tick separates the rarity word from the rank badge."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass3Round15(unittest.TestCase):
    def test_rank_divider_tick(self) -> None:
        body = src()
        self.assertIn('\tlocal rankTick = frame(root, "Rank tick", UDim2.fromOffset(69, 94), UDim2.fromOffset(1, 8), FRAME_RIM)', body)
        self.assertIn("rankTick.BackgroundTransparency = 0.4", body)
        self.assertIn("rankTick.ZIndex = 4", body)
        self.assertLess(body.index("wordLabel.ZIndex = 5"), body.index('local rankTick = frame(root, "Rank tick"'))
        self.assertLess(body.index('local rankTick = frame(root, "Rank tick"'), body.index('local rankBadge = line(root, "Rank"'))
        self.assertEqual(body.count('"Rank tick"'), 1)
        self.assertEqual(body.count('line(root, "Rank", CardArt.RANK_BADGE.x'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
