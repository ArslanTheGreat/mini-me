"""Pass 20 round 14: Collection byId non-finite cleanup."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'for id in pairs(byId) do', '\tfor id in pairs(byId) do\n\t\tif type(id) == "number" and (id ~= id or id == math.huge or id == -math.huge) then\n\t\t\tbyId[id] = nil\n\t\tend\n\tend\n', '\tlocal byId = {}\n', '\tlocal metCount, total = 0, 0\n')


if __name__ == "__main__":
    unittest.main(verbosity=2)
