"""Pass 33 round 17: Mount foot end left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount foot end left', '\t\t\t\tlocal mountFootEndLeft = Instance.new("Frame")\n\t\t\t\tmountFootEndLeft.Name = "Mount foot end left"\n\t\t\t\tmountFootEndLeft.Position = UDim2.new(0, 2, 1, -4)\n\t\t\t\tmountFootEndLeft.Size = UDim2.fromOffset(2, 1)\n\t\t\t\tmountFootEndLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountFootEndLeft.BackgroundTransparency = 0.75\n\t\t\t\tmountFootEndLeft.BorderSizePixel = 0\n\t\t\t\tmountFootEndLeft.ZIndex = 1\n\t\t\t\tmountFootEndLeft.Parent = mount', '\t\t\t\tmountFootLine.Parent = mount', '\t\t\t\tlocal mountFootEndRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
