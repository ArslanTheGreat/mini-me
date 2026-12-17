"""Pass 12 round 10: statText clamps bad level and bond values before formatting."""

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


class CardPass12Round10(unittest.TestCase):
    def test_stat_text_finite_guard(self) -> None:
        body = src(ART)
        clean = '\tif type(level) ~= "number" or level ~= level or level == math.huge or level == -math.huge then\n\t\tlevel = 0\n\tend\n\tlevel = math.max(0, math.min(999, math.floor(level)))\n\tif type(bondPercent) ~= "number" or bondPercent ~= bondPercent or bondPercent == math.huge or bondPercent == -math.huge then\n\t\tbondPercent = 0\n\tend\n\tbondPercent = math.max(0, math.min(100, math.floor(bondPercent)))'
        self.assertIn(clean, body)
        self.assertLess(body.index('local function statText(level: number, bondPercent: number): string\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tlocal full = string.format("LV %d - BOND %d%%", level, bondPercent)'))
        self.assertEqual(body.count('level = math.max(0, math.min(999, math.floor(level)))'), 1)
        self.assertLess(body.index(clean), body.index('\tlocal full = string.format'))
        self.assertEqual(body.count('bondPercent = math.max(0, math.min(100, math.floor(bondPercent)))'), 1)
        self.assertEqual(ART.read_text(encoding='utf-8'), MAP_ART.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
