"""Pass 38 round 17: Stat plate rail cap top left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass38_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Stat plate rail cap top left', '\tlocal statPlateRailCapTopLeft = frame(statPlate, "Stat plate rail cap top left", UDim2.fromScale(0.02, 0.10), UDim2.fromScale(0.02, 0.04), FRAME_RIM)\n\tstatPlateRailCapTopLeft.BackgroundTransparency = 0.65\n\tstatPlateRailCapTopLeft.ZIndex = 5', 'local statPlateRailRight = frame(statPlate, "Stat plate rail right"', 'local statPlateRailFootLeft = frame(statPlate, "Stat plate rail foot left"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
