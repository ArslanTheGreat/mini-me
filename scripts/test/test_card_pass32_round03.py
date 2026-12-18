"""Pass 32 round 03: Tier ink plate rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Tier ink plate rail left', '\tlocal tierInkPlateRailLeft = frame(tierInkPlate, "Tier ink plate rail left", UDim2.fromScale(0.02, 0.15), UDim2.fromScale(0.02, 0.70), FRAME_RIM)\n\ttierInkPlateRailLeft.BackgroundTransparency = 0.65\n\ttierInkPlateRailLeft.ZIndex = 6', '\ttierInkPlate.ZIndex = 5', '\tlocal tierInkPlateRailRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
