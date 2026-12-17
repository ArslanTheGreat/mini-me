"""Pass 10 round 14: the token medallion plate gets a quiet top highlight."""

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


class CardPass10Round14(unittest.TestCase):
    def test_token_plate_top(self) -> None:
        body = src(ART)
        clean = (
            '\tlocal plateTop = frame(tokenPlate, "Plate top", UDim2.fromOffset(3, 2), UDim2.fromOffset(8, 1), TITLE_HIGHLIGHT_INK)\n'
            '\tplateTop.BackgroundTransparency = 0.55\n'
            '\tplateTop.ZIndex = 5'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('plateRingLine.Parent = plateRing'), body.index(clean))
        self.assertLess(body.index(clean), body.index('token(root, rank.token, rank.colour)'))
        self.assertEqual(body.count('"Plate top"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
