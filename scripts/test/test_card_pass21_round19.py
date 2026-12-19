"""Pass 21 round 19: Collection byId stray key cleanup."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'for id, _ in pairs(byId) do', '\tfor id, _ in pairs(byId) do\n\t\tif type(id) ~= "string" and type(id) ~= "number" then\n\t\t\tbyId[id] = nil\n\t\tend\n\tend\n', '\tfor id in pairs(byId) do', '\tlocal metCount, total = 0, 0')
