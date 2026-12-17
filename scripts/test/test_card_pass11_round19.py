"""Pass 11 round 19: the wider card title bar gets a quiet right end cap."""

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


class CardPass11Round19(unittest.TestCase):
    def test_title_end_cap(self) -> None:
        body = src(ART)
        clean = (
            '\tlocal titleEnd = frame(root, "Title end", UDim2.fromOffset(89, 7), UDim2.fromOffset(1, 30), FRAME_INK)\n'
            '\ttitleEnd.BackgroundTransparency = 0.5\n'
            '\ttitleEnd.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('titleBase.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2. the art window'))
        self.assertEqual(body.count('"Title end"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
