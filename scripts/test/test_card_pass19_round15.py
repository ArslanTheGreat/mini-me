"""Pass 19 round 15: Escape clears the stored detail id before closing detail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_escape_clears_detail_id(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'if input.KeyCode == Enum.KeyCode.Escape then\n\t\tdetailGirlId = nil', '\tif input.KeyCode == Enum.KeyCode.Escape then\n\t\tdetailGirlId = nil\n\tend', '\tif processed or UserInputService:GetFocusedTextBox() ~= nil then\n\t\treturn\n\tend\n', '\tif input.KeyCode == Enum.KeyCode.Escape and detail and detail.Visible then')


if __name__ == "__main__":
    unittest.main(verbosity=2)
