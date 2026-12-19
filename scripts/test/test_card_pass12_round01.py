"""Pass 12 round 1: the NOT MET tag gets a dark stroke so it reads over bright cloth art."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass12Round01(unittest.TestCase):
    def test_not_met_tag_stroke(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\t\ttag.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)\n'
            '\t\ttag.TextStrokeTransparency = 0.35\n'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('tag.ZIndex = 8'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local where = line(veil, "Where"'))
        self.assertEqual(body.count('tag.TextStrokeColor3'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
