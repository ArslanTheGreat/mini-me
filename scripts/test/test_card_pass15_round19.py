"""Pass 15 round 19: the description box gets a quiet rarity colour accent line along its top edge."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round19(unittest.TestCase):
    def test_description_accent(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal sentenceAccent = frame(page, "Description accent", UDim2.fromScale(0.06, 0.34), UDim2.fromScale(0.88, 0.008), rank.colour)\n'
            '\tsentenceAccent.BackgroundTransparency = 0.55\n'
            '\tsentenceAccent.ZIndex = 3'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('sentenceRight.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local sentenceRaw = type(g.ability)'))
        self.assertEqual(body.count('"Description accent"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
