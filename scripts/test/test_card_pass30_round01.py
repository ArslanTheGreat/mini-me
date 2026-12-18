"""Pass 30 round 01: Ability plate rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Ability plate rail left', '\tlocal abilityPlateRailLeft = frame(abilityPlate, "Ability plate rail left", UDim2.fromScale(0.02, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)\n\tabilityPlateRailLeft.BackgroundTransparency = 0.65\n\tabilityPlateRailLeft.ZIndex = 5', '\tabilityPlate.ZIndex = 4', '\tlocal abilityPlateRailRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
