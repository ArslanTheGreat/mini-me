"""Pass 37 round 13: Reveal mount top cap left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass37_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal mount top cap left', 'local cinemaMountTopCapLeft = Instance.new("Frame")\ncinemaMountTopCapLeft.Name = "Reveal mount top cap left"\ncinemaMountTopCapLeft.Position = UDim2.fromOffset(1, 1)\ncinemaMountTopCapLeft.Size = UDim2.fromOffset(1, 1)\ncinemaMountTopCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaMountTopCapLeft.BackgroundTransparency = 0.65\ncinemaMountTopCapLeft.BorderSizePixel = 0\ncinemaMountTopCapLeft.ZIndex = 40\ncinemaMountTopCapLeft.Parent = cinemaMount', 'cinemaMountTop.Parent = cinemaMount', 'local cinemaMountRailTop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
