"""Pass 10 round 2: the rarity plate gets a closed right end."""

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


class CardPass10Round02(unittest.TestCase):
    def test_rarity_end_cap(self) -> None:
        body = src(ART)
        clean = (
            '\tlocal rarityEnd = frame(root, "Rarity end", UDim2.fromOffset(89, 92), UDim2.fromOffset(1, 12), FRAME_INK)\n'
            '\trarityEnd.BackgroundTransparency = 0.5\n'
            '\trarityEnd.ZIndex = 4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('rarityLip.ZIndex = 4'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2c. the framed text box'))
        self.assertEqual(body.count('"Rarity end"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
