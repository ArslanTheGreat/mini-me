"""Pass 32 round 09: Mount foot cap left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount foot cap left', '\t\t\t\tlocal mountFootCapLeft = Instance.new("Frame")\n\t\t\t\tmountFootCapLeft.Name = "Mount foot cap left"\n\t\t\t\tmountFootCapLeft.Position = UDim2.new(0, 2, 1, -4)\n\t\t\t\tmountFootCapLeft.Size = UDim2.fromOffset(2, 1)\n\t\t\t\tmountFootCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountFootCapLeft.BackgroundTransparency = 0.65\n\t\t\t\tmountFootCapLeft.BorderSizePixel = 0\n\t\t\t\tmountFootCapLeft.ZIndex = 1\n\t\t\t\tmountFootCapLeft.Parent = mount', 'mountFootLine.Parent = mount', 'local mountTop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
