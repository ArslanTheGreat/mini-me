"""Pass 12 round 5: the description page title holds a fixed 16 px BuilderSansExtraBold."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass12Round05(unittest.TestCase):
    def test_heading_fixed_size(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\theading.TextScaled = false\n'
            '\theading.TextSize = 16\n'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('\t\theading.Text = "?"\n\tend'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local abilityName = abilityParts(g)'))
        self.assertEqual(body.count('heading.TextScaled'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
