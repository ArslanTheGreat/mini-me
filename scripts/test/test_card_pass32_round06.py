"""Pass 32 round 06: Mount lip right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount lip cap right', '\t\t\t\tlocal mountLipCapRight = Instance.new("Frame")\n\t\t\t\tmountLipCapRight.Name = "Mount lip cap right"\n\t\t\t\tmountLipCapRight.Position = UDim2.new(1, -2, 0, 0)\n\t\t\t\tmountLipCapRight.Size = UDim2.fromOffset(2, 2)\n\t\t\t\tmountLipCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountLipCapRight.BackgroundTransparency = 0.50\n\t\t\t\tmountLipCapRight.BorderSizePixel = 0\n\t\t\t\tmountLipCapRight.ZIndex = 1\n\t\t\t\tmountLipCapRight.Parent = mount', 'mountLip.Parent = mount', 'local mountRail = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
