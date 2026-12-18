"""Pass 34 round 07: Reveal mount rail cap left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass34_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal mount rail cap left', 'local cinemaMountRailCapLeft = Instance.new("Frame")\ncinemaMountRailCapLeft.Name = "Reveal mount rail cap left"\ncinemaMountRailCapLeft.Position = UDim2.fromOffset(8, 3)\ncinemaMountRailCapLeft.Size = UDim2.fromOffset(2, 1)\ncinemaMountRailCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaMountRailCapLeft.BackgroundTransparency = 0.65\ncinemaMountRailCapLeft.BorderSizePixel = 0\ncinemaMountRailCapLeft.ZIndex = 40\ncinemaMountRailCapLeft.Parent = cinemaMount', 'cinemaMountRailTop.Parent = cinemaMount', 'local cinemaTopBand = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
