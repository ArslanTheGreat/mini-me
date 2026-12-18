"""Pass 32 round 04: Tier ink plate rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Tier ink plate rail right', '\tlocal tierInkPlateRailRight = frame(tierInkPlate, "Tier ink plate rail right", UDim2.fromScale(0.96, 0.15), UDim2.fromScale(0.02, 0.70), FRAME_RIM)\n\ttierInkPlateRailRight.BackgroundTransparency = 0.65\n\ttierInkPlateRailRight.ZIndex = 6', '\ttierInkPlateRailLeft.ZIndex = 6', '\tlocal rarityStrap = frame')


if __name__ == "__main__":
    unittest.main(verbosity=2)
