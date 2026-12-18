"""Pass 34 round 08: Reveal mount rail cap right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass34_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal mount rail cap right', 'local cinemaMountRailCapRight = Instance.new("Frame")\ncinemaMountRailCapRight.Name = "Reveal mount rail cap right"\ncinemaMountRailCapRight.Position = UDim2.new(1, -10, 0, 3)\ncinemaMountRailCapRight.Size = UDim2.fromOffset(2, 1)\ncinemaMountRailCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaMountRailCapRight.BackgroundTransparency = 0.60\ncinemaMountRailCapRight.BorderSizePixel = 0\ncinemaMountRailCapRight.ZIndex = 40\ncinemaMountRailCapRight.Parent = cinemaMount', 'cinemaMountRailTop.Parent = cinemaMount', 'local cinemaTopBand = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
