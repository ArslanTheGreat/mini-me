"""Pass 28 round 01: Bond line plate top rail."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Bond line plate top rail', """	local bondLinePlateTop = frame(bondLinePlate, "Bond line plate top rail", UDim2.fromScale(0.02, 0.06), UDim2.fromScale(0.96, 0.04), TITLE_HIGHLIGHT_INK)
	bondLinePlateTop.BackgroundTransparency = 0.55
	bondLinePlateTop.ZIndex = 5""", 'bondLinePlate.ZIndex = 4', 'local bondLinePlateRailLeft = frame(bondLinePlate, "Bond line plate rail left"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
