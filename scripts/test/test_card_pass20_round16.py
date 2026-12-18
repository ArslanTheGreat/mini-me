"""Pass 20 round 16: Party edge valid id guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '\t\t\tif type(g.id) == "string" or (type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge) then\n\t\t\t\ttable.insert(others, g)', '\t\t\tif type(g.id) == "string" or (type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge) then\n\t\t\t\ttable.insert(others, g)\n\t\t\tend\n', '\t\tlocal g = girlById(party[i])\n', '\tedge.Visible = #others > 0\n')


if __name__ == "__main__":
    unittest.main(verbosity=2)
