"""Pass 23 round 14: Mount side foot left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount side foot left', '\t\t\t\tlocal mountSideFootLeft = Instance.new("Frame")\n\t\t\t\tmountSideFootLeft.Name = "Mount side foot left"\n\t\t\t\tmountSideFootLeft.Position = UDim2.new(0, 1, 1, -3)\n\t\t\t\tmountSideFootLeft.Size = UDim2.new(0, 1, 0, 1)\n\t\t\t\tmountSideFootLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountSideFootLeft.BackgroundTransparency = 0.7\n\t\t\t\tmountSideFootLeft.BorderSizePixel = 0\n\t\t\t\tmountSideFootLeft.ZIndex = 1\n\t\t\t\tmountSideFootLeft.Parent = mount\n', '\t\t\t\tmountLeft.Parent = mount\n', '\t\t\t\tlocal mountRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
