"""Pass 32 round 19: Mount lip cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount lip cap left', '\t\t\t\tlocal mountLipCapLeft = Instance.new("Frame")\n\t\t\t\tmountLipCapLeft.Name = "Mount lip cap left"\n\t\t\t\tmountLipCapLeft.Position = UDim2.new(0, 1, 0, 0)\n\t\t\t\tmountLipCapLeft.Size = UDim2.fromOffset(1, 2)\n\t\t\t\tmountLipCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountLipCapLeft.BackgroundTransparency = 0.5\n\t\t\t\tmountLipCapLeft.BorderSizePixel = 0\n\t\t\t\tmountLipCapLeft.ZIndex = 1\n\t\t\t\tmountLipCapLeft.Parent = mount', '\t\t\t\tmountCornerTopRight.Parent = mount', '\t\t\t\tlocal mountLipCapRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
