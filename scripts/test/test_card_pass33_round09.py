"""Pass 33 round 09: Mount rail cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount rail cap left', '\t\t\t\tlocal mountRailCapLeft = Instance.new("Frame")\n\t\t\t\tmountRailCapLeft.Name = "Mount rail cap left"\n\t\t\t\tmountRailCapLeft.Position = UDim2.fromOffset(8, 2)\n\t\t\t\tmountRailCapLeft.Size = UDim2.fromOffset(2, 3)\n\t\t\t\tmountRailCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountRailCapLeft.BackgroundTransparency = 0.65\n\t\t\t\tmountRailCapLeft.BorderSizePixel = 0\n\t\t\t\tmountRailCapLeft.ZIndex = 1\n\t\t\t\tmountRailCapLeft.Parent = mount', '\t\t\t\tmountRail.Parent = mount', '\t\t\t\tlocal mountRailCapRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
