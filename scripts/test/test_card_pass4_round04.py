"""Pass 4 round 4: a quiet dark stroke on the rarity word keeps rank letters crisp on every strip colour."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round04(unittest.TestCase):
    def test_rarity_word_stroke(self) -> None:
        body = src()
        self.assertIn("\twordLabel.ZIndex = 5\n\twordLabel.TextStrokeColor3 = TITLE_BAR_INK\n\twordLabel.TextStrokeTransparency = 0.7", body)
        self.assertLess(body.index("wordLabel.TextStrokeTransparency = 0.7"), body.index('local rankTick = frame(root, "Rank tick"'))
        self.assertEqual(body.count("wordLabel.TextStrokeColor3"), 1)
        self.assertEqual(body.count("wordLabel.TextStrokeTransparency"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
