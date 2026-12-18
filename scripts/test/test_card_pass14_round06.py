"""Pass 14 round 6: the description box gets a quiet right inner side line to match the left side."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass14Round06(unittest.TestCase):
    def test_description_right(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal sentenceRight = frame(sentenceBox, "Description right", UDim2.fromScale(0.945, 0.12), UDim2.fromScale(0.015, 0.76), FRAME_RIM)\n'
            '\tsentenceRight.BackgroundTransparency = 0.7\n'
            '\tsentenceRight.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('sentenceSide.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local sentenceRaw = type(g.ability)'))
        self.assertEqual(body.count('"Description right"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
