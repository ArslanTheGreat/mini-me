"""Pass 38 round 19: Tier ink plate rail cap top left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass38_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Tier ink plate rail cap top left', '\tlocal tierInkPlateRailCapTopLeft = frame(tierInkPlate, "Tier ink plate rail cap top left", UDim2.fromScale(0.02, 0.11), UDim2.fromScale(0.02, 0.04), FRAME_RIM)\n\ttierInkPlateRailCapTopLeft.BackgroundTransparency = 0.65\n\ttierInkPlateRailCapTopLeft.ZIndex = 6', 'local tierInkPlateRailRight = frame(tierInkPlate, "Tier ink plate rail right"', 'local tierInkPlateRailFootLeft = frame(tierInkPlate, "Tier ink plate rail foot left"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
