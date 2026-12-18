"""Pass 19 round 17: edge card tap ignores a bad girl id."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_edge_tap_valid_id_guard(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'button.Activated:Connect(function()\n\t\t\tif not (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id', '\t\t\tif not (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id and girl.id ~= math.huge and girl.id ~= -math.huge)) then\n\t\t\t\treturn\n\t\t\tend', '\t\tbutton.Activated:Connect(function()\n', '\t\t\tlocal list = table.clone(type(state.party) == "table" and state.party or {})')


if __name__ == "__main__":
    unittest.main(verbosity=2)
