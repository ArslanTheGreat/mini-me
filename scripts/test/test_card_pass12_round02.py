"""Pass 12 round 2: the NOT MET zone line gets a dark stroke so the zone name reads on the veil."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass12Round02(unittest.TestCase):
    def test_not_met_where_stroke(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\t\twhere.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)\n'
            '\t\twhere.TextStrokeTransparency = 0.45\n'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('where.ZIndex = 8'), body.index(clean))
        self.assertLess(body.index(clean), body.index('_ = LINE_INK'))
        self.assertEqual(body.count('where.TextStrokeColor3'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
