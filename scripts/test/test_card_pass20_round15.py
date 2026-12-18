"""Pass 20 round 15: Reveal chip fallback print cleanup."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'local chipFallbackClean = string.gsub(revealChip.Text, "%c+", " ")', '\tlocal chipFallbackClean = string.gsub(revealChip.Text, "%c+", " ")\n\trevealChip.Text = chipFallbackClean\n', '\tif girl and type(girl.name) == "string" and not string.find(chipName, "%S") then\n', '\tif not string.find(chipName, "%S") then\n\t\tlocal chipId')


if __name__ == "__main__":
    unittest.main(verbosity=2)
