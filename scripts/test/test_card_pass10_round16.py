"""Pass 10 round 16: the rarity plate gets a matching left start line."""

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


class CardPass10Round16(unittest.TestCase):
    def test_rarity_start_cap(self) -> None:
        body = src(ART)
        clean = (
            '\tlocal rarityStart = frame(root, "Rarity start", UDim2.fromOffset(6, 92), UDim2.fromOffset(1, 12), FRAME_RIM)\n'
            '\trarityStart.BackgroundTransparency = 0.55\n'
            '\trarityStart.ZIndex = 4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('rarityEdge.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local rarityLip = frame(root, "Rarity lip"'))
        self.assertEqual(body.count('"Rarity start"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
