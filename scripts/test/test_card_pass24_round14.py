"""Pass 24 round 14: Reveal name plate rail top."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal name plate rail top', 'local cinemaNameRailTop = Instance.new("Frame")\ncinemaNameRailTop.Name = "Reveal name plate rail top"\ncinemaNameRailTop.Position = UDim2.fromOffset(2, 2)\ncinemaNameRailTop.Size = UDim2.new(1, -4, 0, 1)\ncinemaNameRailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaNameRailTop.BackgroundTransparency = 0.75\ncinemaNameRailTop.BorderSizePixel = 0\ncinemaNameRailTop.ZIndex = 40\ncinemaNameRailTop.Parent = cinemaNamePlate', 'cinemaNamePlate.Parent = cinema', 'local cinemaNameEdge = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
