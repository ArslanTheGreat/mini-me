"""Pass 14 round 4: a quiet dark rule separates the rank edge band from the card content."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass14Round04(unittest.TestCase):
    def test_band_rule(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal bandRule = frame(root, "Band rule", UDim2.fromOffset(9, 6), UDim2.fromOffset(1, 128), FRAME_INK)\n'
            '\tbandRule.BackgroundTransparency = 0.6\n'
            '\tbandRule.ZIndex = 3'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('bandFoot.ZIndex = 4'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 4. the shape token'))
        self.assertEqual(body.count('"Band rule"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
