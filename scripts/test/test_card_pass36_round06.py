"""Pass 36 round 14: Reveal mount top cap right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass36_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal mount top cap right', 'local cinemaMountTopCapRight = Instance.new("Frame")\ncinemaMountTopCapRight.Name = "Reveal mount top cap right"\ncinemaMountTopCapRight.Position = UDim2.new(1, -2, 0, 1)\ncinemaMountTopCapRight.Size = UDim2.fromOffset(1, 1)\ncinemaMountTopCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaMountTopCapRight.BackgroundTransparency = 0.60\ncinemaMountTopCapRight.BorderSizePixel = 0\ncinemaMountTopCapRight.ZIndex = 40\ncinemaMountTopCapRight.Parent = cinemaMount', 'cinemaMountTop.Parent = cinemaMount', 'local cinemaMountRailTop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
