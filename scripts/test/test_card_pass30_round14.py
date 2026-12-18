"""Pass 30 round 14: Mount corner top right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount corner top right', '\t\t\t\tlocal mountCornerTopRight = Instance.new("Frame")\n\t\t\t\tmountCornerTopRight.Name = "Mount corner top right"\n\t\t\t\tmountCornerTopRight.Position = UDim2.new(1, -2, 0, 1)\n\t\t\t\tmountCornerTopRight.Size = UDim2.fromOffset(1, 1)\n\t\t\t\tmountCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountCornerTopRight.BackgroundTransparency = 0.6\n\t\t\t\tmountCornerTopRight.BorderSizePixel = 0\n\t\t\t\tmountCornerTopRight.ZIndex = 1\n\t\t\t\tmountCornerTopRight.Parent = mount', '\t\t\t\tmountCornerTopLeft.Parent = mount', '\t\t\t\tlocal mountRail = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
