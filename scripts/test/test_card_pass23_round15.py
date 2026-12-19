"""Pass 23 round 15: Mount side foot right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount side foot right', '\t\t\t\tlocal mountSideFootRight = Instance.new("Frame")\n\t\t\t\tmountSideFootRight.Name = "Mount side foot right"\n\t\t\t\tmountSideFootRight.Position = UDim2.new(1, -2, 1, -3)\n\t\t\t\tmountSideFootRight.Size = UDim2.new(0, 1, 0, 1)\n\t\t\t\tmountSideFootRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountSideFootRight.BackgroundTransparency = 0.7\n\t\t\t\tmountSideFootRight.BorderSizePixel = 0\n\t\t\t\tmountSideFootRight.ZIndex = 1\n\t\t\t\tmountSideFootRight.Parent = mount\n', '\t\t\t\tmountRight.Parent = mount\n', '\t\t\t\tfor _, bracket in ipairs({')


if __name__ == "__main__":
    unittest.main(verbosity=2)
