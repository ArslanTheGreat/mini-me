"""Pass 12 round 1: the tap page gets a quiet Facts rule above the stat strip."""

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


class CardPass12Round01(unittest.TestCase):
    def test_page_facts_rule(self) -> None:
        body = src(ART)
        clean = '\tlocal factsRule = frame(page, "Facts rule", UDim2.fromScale(0.09, 0.735), UDim2.fromScale(0.82, 0.003), FRAME_RIM)\n\tfactsRule.BackgroundTransparency = 0.65\n\tfactsRule.ZIndex = 2'
        self.assertIn(clean, body)
        self.assertLess(body.index('\tsentence.ZIndex = 5\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tlocal statStrip = frame(page, "Page stat strip",'))
        self.assertEqual(body.count('Facts rule'), 1)
        self.assertLess(body.index('sentenceFoot.ZIndex = 2'), body.index(clean))
        self.assertEqual(ART.read_text(encoding='utf-8'), MAP_ART.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
