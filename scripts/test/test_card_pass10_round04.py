"""Pass 10 round 4: the tap page stats strip gets a bottom line."""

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


class CardPass10Round04(unittest.TestCase):
    def test_page_stat_foot(self) -> None:
        body = src(ART)
        clean = (
            '\tlocal statFoot = frame(statStrip, "Page stat foot", UDim2.fromScale(0.04, 0.86), UDim2.fromScale(0.92, 0.1), FRAME_INK)\n'
            '\tstatFoot.BackgroundTransparency = 0.55\n'
            '\tstatFoot.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('statTop.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local facts = text(page, "Facts"'))
        self.assertEqual(body.count('"Page stat foot"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
