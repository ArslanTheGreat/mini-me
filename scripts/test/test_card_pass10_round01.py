"""Pass 10 round 1: the card art window gets a quiet bottom lip."""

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


class CardPass10Round01(unittest.TestCase):
    def test_art_base_lip(self) -> None:
        body = src(ART)
        clean = (
            '\tlocal artBase = frame(root, "Art base", UDim2.fromOffset(6, 89), UDim2.fromOffset(84, 1), FRAME_INK)\n'
            '\tartBase.BackgroundTransparency = 0.55\n'
            '\tartBase.ZIndex = 3'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('artTop.ZIndex = 3'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2b. the rarity strip'))
        self.assertEqual(body.count('"Art base"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
