"""Pass 31 round 02: Ability plate rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Ability plate rail right', '\tlocal abilityPlateRailRight = frame(abilityPlate, "Ability plate rail right", UDim2.fromScale(0.96, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)\n\tabilityPlateRailRight.BackgroundTransparency = 0.65\n\tabilityPlateRailRight.ZIndex = 5', '\tabilityPlateRailLeft.ZIndex = 5', '\tlocal abilityRule = frame')


if __name__ == "__main__":
    unittest.main(verbosity=2)
