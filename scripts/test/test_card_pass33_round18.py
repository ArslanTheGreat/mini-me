"""Pass 33 round 18: Mount foot end right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount foot end right', '\t\t\t\tlocal mountFootEndRight = Instance.new("Frame")\n\t\t\t\tmountFootEndRight.Name = "Mount foot end right"\n\t\t\t\tmountFootEndRight.Position = UDim2.new(1, -4, 1, -4)\n\t\t\t\tmountFootEndRight.Size = UDim2.fromOffset(2, 1)\n\t\t\t\tmountFootEndRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountFootEndRight.BackgroundTransparency = 0.75\n\t\t\t\tmountFootEndRight.BorderSizePixel = 0\n\t\t\t\tmountFootEndRight.ZIndex = 1\n\t\t\t\tmountFootEndRight.Parent = mount', '\t\t\t\tmountFootEndLeft.ZIndex = 1', '\t\t\t\tlocal mountTop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
