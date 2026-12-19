"""Pass 14 round 7: the page stat strip gets a quiet inner left side line aligned with the description box."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass14Round07(unittest.TestCase):
    def test_stat_side(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal statSide = frame(statStrip, "Page stat side", UDim2.fromScale(0.04, 0.24), UDim2.fromScale(0.015, 0.52), FRAME_RIM)\n'
            '\tstatSide.BackgroundTransparency = 0.6\n'
            '\tstatSide.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('statFoot.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local facts = text(page, "Facts"'))
        self.assertEqual(body.count('"Page stat side"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
