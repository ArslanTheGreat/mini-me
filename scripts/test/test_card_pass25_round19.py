"""Pass 25 round 19: Draw name control fallback guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'displayName = string.gsub(tostring(displayName), "%c+", " ")', '\tif string.find(displayName, "%c") then\n\t\tdisplayName = string.gsub(tostring(displayName), "%c+", " ")\n\t\tif string.find(displayName, "%S") == nil then\n\t\t\tdisplayName = "?"\n\t\tend\n\tend', '\tif string.find(displayName, "%S") == nil and (type(g.id) == "string"', '\tlocal zoneName = type(g.zoneName) == "string" and g.zoneName or ""')


if __name__ == "__main__":
    unittest.main(verbosity=2)
