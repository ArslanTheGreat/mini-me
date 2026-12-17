"""Pass 12 round 6: the ability pill gets a quiet top highlight."""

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


class CardPass12Round06(unittest.TestCase):
    def test_ability_pill_top_highlight(self) -> None:
        body = src(ART)
        clean = '\tlocal pillTop = frame(pill, "Ability pill top", UDim2.fromScale(0.05, 0.08), UDim2.fromScale(0.9, 0.12), TITLE_HIGHLIGHT_INK)\n\tpillTop.BackgroundTransparency = 0.6\n\tpillTop.ZIndex = 5'
        self.assertIn(clean, body)
        self.assertLess(body.index('\tpillEdge.Parent = pill\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tlocal pillText = text(pill, "Ability name"'))
        self.assertEqual(body.count('Ability pill top'), 1)
        self.assertEqual(ART.read_text(encoding='utf-8'), MAP_ART.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
