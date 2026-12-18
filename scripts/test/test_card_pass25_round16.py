"""Pass 25 round 16: Reveal name plate rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal name plate rail right', 'local cinemaNameRailRight = Instance.new("Frame")\ncinemaNameRailRight.Name = "Reveal name plate rail right"\ncinemaNameRailRight.Position = UDim2.new(1, -3, 0, 3)\ncinemaNameRailRight.Size = UDim2.new(0, 1, 1, -6)\ncinemaNameRailRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaNameRailRight.BackgroundTransparency = 0.75\ncinemaNameRailRight.BorderSizePixel = 0\ncinemaNameRailRight.ZIndex = 40\ncinemaNameRailRight.Parent = cinemaNamePlate', 'cinemaNameRailLeft.ZIndex = 40', 'local cinemaNameEdge = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
