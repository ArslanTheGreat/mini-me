"""Pass 21 round 18: Page facts non-string fields guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'local safeFactsRow = {}', '\tif type(g.family) ~= "string" or type(g.role) ~= "string" or type(g.rarity) ~= "string" then\n\t\tlocal safeFactsRow = {}\n\t\tfor key, value in pairs(g) do\n\t\t\tsafeFactsRow[key] = value\n\t\tend\n\t\tif type(safeFactsRow.family) ~= "string" then\n\t\t\tsafeFactsRow.family = ""\n\t\tend\n\t\tif type(safeFactsRow.role) ~= "string" then\n\t\t\tsafeFactsRow.role = ""\n\t\tend\n\t\tif type(safeFactsRow.rarity) ~= "string" then\n\t\t\tsafeFactsRow.rarity = "Rough"\n\t\tend\n\t\tg = safeFactsRow\n\tend\n', '\tlocal factsPlate = frame(page, "Facts plate"', '\tlocal facts = text(page, "Facts"')
