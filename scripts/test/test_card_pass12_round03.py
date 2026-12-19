"""Pass 12 round 3: the heritage line lifts toward paper so dark trim colours still read on stone."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass12Round03(unittest.TestCase):
    def test_heritage_contrast(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = '\t\theritageLine.TextColor3 = tint(trimOf(g), PAGE_INK, 0.55)\n'
        self.assertIn(clean, body)
        self.assertLess(body.index('heritageLine.TextTransparency = 0.25'), body.index(clean))
        self.assertLess(body.index(clean), body.index('heritageLine.ZIndex = 5'))
        self.assertEqual(body.count('heritageLine.TextColor3'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
