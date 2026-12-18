"""Pass 14 round 2: the card face ability line gets a dark stroke so it reads at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass14Round02(unittest.TestCase):
    def test_ability_stroke(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tattackLabel.TextStrokeColor3 = TITLE_BAR_INK\n'
            '\tattackLabel.TextStrokeTransparency = 0.6'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('attackLabel.ZIndex = 5'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 7. the stat strip:'))
        self.assertEqual(body.count('attackLabel.TextStrokeColor3'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
