"""Pass 25 round 15: Reveal name plate rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal name plate rail left', 'local cinemaNameRailLeft = Instance.new("Frame")\ncinemaNameRailLeft.Name = "Reveal name plate rail left"\ncinemaNameRailLeft.Position = UDim2.fromOffset(2, 3)\ncinemaNameRailLeft.Size = UDim2.new(0, 1, 1, -6)\ncinemaNameRailLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaNameRailLeft.BackgroundTransparency = 0.75\ncinemaNameRailLeft.BorderSizePixel = 0\ncinemaNameRailLeft.ZIndex = 40\ncinemaNameRailLeft.Parent = cinemaNamePlate', 'cinemaNameRailBottom.Parent = cinemaNamePlate', 'local cinemaNameEdge = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
