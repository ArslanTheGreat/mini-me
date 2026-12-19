"""Pass 13 round 4: the page heritage line holds a fixed 12 px instead of scaling down."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass13Round04(unittest.TestCase):
    def test_heritage_fixed_size(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\t\theritageLine.TextScaled = false\n'
            '\t\theritageLine.TextSize = CardArt.LINE_SIZE\n'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('heritageLine.ZIndex = 5'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tend\n\treturn page'))
        self.assertEqual(body.count('heritageLine.TextScaled'), 1)
        self.assertEqual(body.count('TextScaled = true'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
