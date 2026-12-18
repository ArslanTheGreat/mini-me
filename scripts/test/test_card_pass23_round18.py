"""Pass 23 round 18: Page heritage non-string guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'local safeHeritageRow = {}', '\tif g.heritage ~= nil and type(g.heritage) ~= "string" then\n\t\tlocal safeHeritageRow = {}\n\t\tfor key, value in pairs(g) do\n\t\t\tsafeHeritageRow[key] = value\n\t\tend\n\t\tsafeHeritageRow.heritage = nil\n\t\tg = safeHeritageRow\n\tend\n', '\tbondLine.TextStrokeTransparency = 0.35\n', '\t-- Pass 108: heritage is a plain label')


if __name__ == "__main__":
    unittest.main(verbosity=2)
