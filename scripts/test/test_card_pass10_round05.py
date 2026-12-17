"""Pass 10 round 5: the tap page description box gets a bottom line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass10Round05(unittest.TestCase):
    def test_description_foot(self) -> None:
        body = src(ART)
        clean = (
            '\tlocal sentenceFoot = frame(sentenceBox, "Description foot", UDim2.fromScale(0.04, 0.94), UDim2.fromScale(0.92, 0.04), FRAME_RIM)\n'
            '\tsentenceFoot.BackgroundTransparency = 0.6\n'
            '\tsentenceFoot.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('sentenceTop.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local sentenceRaw = type(g.ability) == "string" and g.ability or ""'))
        self.assertEqual(body.count('"Description foot"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
