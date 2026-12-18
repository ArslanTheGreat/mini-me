"""Pass 32 round 15: Mount corner bottom left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount corner bottom left', '\t\t\t\tlocal mountCornerBottomLeft = Instance.new("Frame")\n\t\t\t\tmountCornerBottomLeft.Name = "Mount corner bottom left"\n\t\t\t\tmountCornerBottomLeft.Position = UDim2.new(0, 1, 1, -2)\n\t\t\t\tmountCornerBottomLeft.Size = UDim2.fromOffset(1, 2)\n\t\t\t\tmountCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountCornerBottomLeft.BackgroundTransparency = 0.6\n\t\t\t\tmountCornerBottomLeft.BorderSizePixel = 0\n\t\t\t\tmountCornerBottomLeft.ZIndex = 1\n\t\t\t\tmountCornerBottomLeft.Parent = mount', '\t\t\t\tmountSideFootRight.Parent = mount', '\t\t\t\tlocal mountCornerBottomRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
