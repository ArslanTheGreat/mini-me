"""Pass 15 round 13: the page bond track gets a bright top lip so the bar reads richer at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round13(unittest.TestCase):
    def test_bond_track_lip(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal bondTrackLip = frame(bondTrack, "Bond track lip", UDim2.fromScale(0.02, 0.18), UDim2.fromScale(0.96, 0.28), Color3.fromRGB(186, 176, 158))\n'
            '\tbondTrackLip.BackgroundTransparency = 0.65\n'
            '\tbondTrackLip.ZIndex = 4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('bondTrackEdge.Parent = bondTrack'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local bondFill = frame(bondTrack'))
        self.assertEqual(body.count('"Bond track lip"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
