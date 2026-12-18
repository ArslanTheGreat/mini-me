"""Pass 14 round 3: the card face stat line gets a dark stroke so it reads at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass14Round03(unittest.TestCase):
    def test_stat_stroke(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tstatLabel.TextStrokeColor3 = TITLE_BAR_INK\n'
            '\tstatLabel.TextStrokeTransparency = 0.55'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('statLabel.ZIndex = 5'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- not met: dark, quiet, and still a card'))
        self.assertEqual(body.count('statLabel.TextStrokeColor3'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
