"""Pass 24 round 15: Reveal name plate rail bottom."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal name plate rail bottom', 'local cinemaNameRailBottom = Instance.new("Frame")\ncinemaNameRailBottom.Name = "Reveal name plate rail bottom"\ncinemaNameRailBottom.Position = UDim2.new(0, 2, 1, -3)\ncinemaNameRailBottom.Size = UDim2.new(1, -4, 0, 1)\ncinemaNameRailBottom.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaNameRailBottom.BackgroundTransparency = 0.75\ncinemaNameRailBottom.BorderSizePixel = 0\ncinemaNameRailBottom.ZIndex = 40\ncinemaNameRailBottom.Parent = cinemaNamePlate', 'cinemaNameRailTop.Parent = cinemaNamePlate', 'local cinemaNameEdge = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
