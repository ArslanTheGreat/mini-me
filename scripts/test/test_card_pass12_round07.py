"""Pass 12 round 7: the bond track gets a quiet top highlight."""

from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass12Round07(unittest.TestCase):
    def test_bond_track_top_line(self) -> None:
        body = src(ART)
        clean = '\tlocal bondTrackTop = frame(bondTrack, "Bond track top", UDim2.fromScale(0, 0), UDim2.fromScale(1, 0.18), TITLE_HIGHLIGHT_INK)\n\tbondTrackTop.BackgroundTransparency = 0.55\n\tbondTrackTop.ZIndex = 4'
        self.assertIn(clean, body)
        self.assertLess(body.index('\tbondTrackEdge.Parent = bondTrack\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tlocal bondFill = frame(bondTrack, "Bond fill",'))
        self.assertEqual(body.count('Bond track top'), 1)
        self.assertEqual(ART.read_text(encoding='utf-8'), MAP_ART.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
