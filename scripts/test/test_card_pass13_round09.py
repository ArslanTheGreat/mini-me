"""Pass 13 round 9: the description box gets a quiet inner left side line beside the ability text."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass13Round09(unittest.TestCase):
    def test_description_side(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal sentenceSide = frame(sentenceBox, "Description side", UDim2.fromScale(0.04, 0.12), UDim2.fromScale(0.015, 0.76), FRAME_RIM)\n'
            '\tsentenceSide.BackgroundTransparency = 0.55\n'
            '\tsentenceSide.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('sentenceFoot.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local sentenceRaw = type(g.ability)'))
        self.assertEqual(body.count('"Description side"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
