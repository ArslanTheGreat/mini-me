"""Pass 15 round 16: the art window floor gets a subtle rarity colour line as a quiet rarity cue."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round16(unittest.TestCase):
    def test_art_rank_line(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal artRankLine = frame(root, "Art rank line", UDim2.fromOffset(6, 88), UDim2.fromOffset(84, 1), rank.colour)\n'
            '\tartRankLine.BackgroundTransparency = 0.5\n'
            '\tartRankLine.ZIndex = 4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('artBase.ZIndex = 3'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- pass 11: four static picture-frame corner brackets'))
        self.assertEqual(body.count('"Art rank line"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
