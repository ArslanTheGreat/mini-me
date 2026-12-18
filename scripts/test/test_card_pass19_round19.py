"""Pass 19 round 19: statText clamps level and bond percentage before formatting."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_stat_text_finite_guard(self) -> None:
        check_pin(self, ART, MAP_ART, 'level = math.max(0, math.min(999, math.floor(level)))', '\tif type(level) ~= "number" or level ~= level or level == math.huge or level == -math.huge then\n\t\tlevel = 0\n\tend\n\tlevel = math.max(0, math.min(999, math.floor(level)))\n\tif type(bondPercent) ~= "number" or bondPercent ~= bondPercent or bondPercent == math.huge or bondPercent == -math.huge then\n\t\tbondPercent = 0\n\tend\n\tbondPercent = math.max(0, math.min(100, math.floor(bondPercent)))', 'local function statText(level: number, bondPercent: number): string\n', '\tlocal full = string.format("LV %d - BOND %d%%", level, bondPercent)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
