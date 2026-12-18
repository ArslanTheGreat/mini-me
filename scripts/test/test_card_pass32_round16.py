"""Pass 32 round 16: Mount corner bottom right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount corner bottom right', '\t\t\t\tlocal mountCornerBottomRight = Instance.new("Frame")\n\t\t\t\tmountCornerBottomRight.Name = "Mount corner bottom right"\n\t\t\t\tmountCornerBottomRight.Position = UDim2.new(1, -2, 1, -2)\n\t\t\t\tmountCornerBottomRight.Size = UDim2.fromOffset(1, 2)\n\t\t\t\tmountCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountCornerBottomRight.BackgroundTransparency = 0.6\n\t\t\t\tmountCornerBottomRight.BorderSizePixel = 0\n\t\t\t\tmountCornerBottomRight.ZIndex = 1\n\t\t\t\tmountCornerBottomRight.Parent = mount', '\t\t\t\tmountCornerBottomLeft.Parent = mount', '\t\t\t\tfor _, bracket in ipairs({')


if __name__ == "__main__":
    unittest.main(verbosity=2)
