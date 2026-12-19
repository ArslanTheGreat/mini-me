"""Pass 21 round 17: Page heading fallback control cleanup."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'heading.Text = string.gsub(heading.Text, "%c+", " ")', '\theading.Text = string.gsub(heading.Text, "%c+", " ")\n', '\t\t\theading.Text = headingFallback\n\t\tend\n\tend\n', '\tif string.match(heading.Text, "%S") == nil then')
