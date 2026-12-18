"""Pass 32 round 10: Mount foot cap right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount foot cap right', '\t\t\t\tlocal mountFootCapRight = Instance.new("Frame")\n\t\t\t\tmountFootCapRight.Name = "Mount foot cap right"\n\t\t\t\tmountFootCapRight.Position = UDim2.new(1, -4, 1, -4)\n\t\t\t\tmountFootCapRight.Size = UDim2.fromOffset(2, 1)\n\t\t\t\tmountFootCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountFootCapRight.BackgroundTransparency = 0.60\n\t\t\t\tmountFootCapRight.BorderSizePixel = 0\n\t\t\t\tmountFootCapRight.ZIndex = 1\n\t\t\t\tmountFootCapRight.Parent = mount', 'mountFootLine.Parent = mount', 'local mountTop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
