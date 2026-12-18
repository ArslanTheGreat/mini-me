"""Pass 12 round 6: the bond line keeps a fixed 12 px instead of scaling down."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass12Round06(unittest.TestCase):
    def test_bond_line_fixed_size(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tbondLine.TextScaled = false\n'
            '\tbondLine.TextSize = CardArt.LINE_SIZE\n'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('bondLine.ZIndex = 5'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- Pass 108: heritage is a plain label'))
        self.assertEqual(body.count('bondLine.TextScaled'), 1)
        self.assertEqual(body.count('TextScaled = true'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
