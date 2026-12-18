"""Pass 24 round 18: Awaits picture non-string id guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'if type(g.id) ~= "string" then', '\tif type(g.id) ~= "string" then\n\t\treturn false\n\tend', '\tif g == nil or CardArt.artId(g) ~= 0 then', '\tfor _, id in ipairs(CardArt.PENDING) do')


if __name__ == "__main__":
    unittest.main(verbosity=2)
