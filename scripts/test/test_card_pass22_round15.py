"""Pass 22 round 15: Reveal mount top inner rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Reveal mount rail top"', 'local cinemaMountRailTop = Instance.new("Frame")\ncinemaMountRailTop.Name = "Reveal mount rail top"\ncinemaMountRailTop.Position = UDim2.fromOffset(10, 3)\ncinemaMountRailTop.Size = UDim2.new(1, -20, 0, 1)\ncinemaMountRailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaMountRailTop.BackgroundTransparency = 0.75\ncinemaMountRailTop.BorderSizePixel = 0\ncinemaMountRailTop.ZIndex = 40\ncinemaMountRailTop.Parent = cinemaMount\n', 'cinemaMountTop.Parent = cinemaMount\n', 'local cinemaTopBand = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
