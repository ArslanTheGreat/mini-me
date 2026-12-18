"""Pass 20 round 13: Reveal play id guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'if not (type(girlId) == "string" or (type(girlId) == "number" and girlId == girlId and girlId ~= math.huge and girlId ~= -math.huge)) then', '\tif not (type(girlId) == "string" or (type(girlId) == "number" and girlId == girlId and girlId ~= math.huge and girlId ~= -math.huge)) then\n\t\treturn\n\tend\n', 'playReveal = function(girlId)\n', '\tlocal girl = girlById(girlId)\n\tif not girl then')


if __name__ == "__main__":
    unittest.main(verbosity=2)
