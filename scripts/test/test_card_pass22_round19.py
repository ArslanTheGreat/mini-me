"""Pass 22 round 19: Page level non-string guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'local safeLevelRow = {}', '\tif type(g.level) ~= "string" and type(g.level) ~= "number" then\n\t\tlocal safeLevelRow = {}\n\t\tfor key, value in pairs(g) do\n\t\t\tsafeLevelRow[key] = value\n\t\tend\n\t\tsafeLevelRow.level = 0\n\t\tg = safeLevelRow\n\tend\n', '\tif type(opts.bond) ~= "number" and type(opts.bond) ~= "string" then\n\t\topts = { count = opts.count, bond = nil, met = opts.met }\n\tend\n', '\t-- pass 232: same level and bond guards as the card face')


if __name__ == "__main__":
    unittest.main(verbosity=2)
