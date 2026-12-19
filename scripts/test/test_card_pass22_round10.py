"""Pass 22 round 10: Heritage rule right cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Heritage rule right"', '\t\tlocal heritageRuleRight = frame(page, "Heritage rule right", UDim2.fromScale(0.904, 0.931), UDim2.fromScale(0.006, 0.014), FRAME_RIM)\n\t\theritageRuleRight.BackgroundTransparency = 0.5\n\t\theritageRuleRight.ZIndex = 3\n', '\t\theritageRuleLeft.ZIndex = 3\n', '\t\tlocal heritagePlate = frame(page, "Heritage plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
