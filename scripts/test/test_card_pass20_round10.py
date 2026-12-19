"""Pass 20 round 10: Binder mount top inner rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Mount rail top"', '\t\t\t\tlocal mountRail = Instance.new("Frame")\n\t\t\t\tmountRail.Name = "Mount rail top"\n\t\t\t\tmountRail.Position = UDim2.fromOffset(10, 3)\n\t\t\t\tmountRail.Size = UDim2.new(1, -20, 0, 1)\n\t\t\t\tmountRail.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountRail.BackgroundTransparency = 0.75\n\t\t\t\tmountRail.BorderSizePixel = 0\n\t\t\t\tmountRail.ZIndex = 1\n\t\t\t\tmountRail.Parent = mount\n', 'mountLip.Name = "Mount lip"', '\t\t\t\tlocal mountLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
