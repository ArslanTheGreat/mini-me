"""Pass 10 round 3: the card frame gets a matching left depth line."""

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


class CardPass10Round03(unittest.TestCase):
    def test_frame_left_depth(self) -> None:
        body = src(ART)
        clean = (
            '\tlocal frameLeft = frame(root, "Frame left", UDim2.fromOffset(2, 6), UDim2.fromOffset(1, 128), FRAME_RIM)\n'
            '\tframeLeft.BackgroundTransparency = 0.7\n'
            '\tframeLeft.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('frameTop.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2d. one static 1 px shine line'))
        self.assertEqual(body.count('"Frame left"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
