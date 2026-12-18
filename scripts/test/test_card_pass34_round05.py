"""Pass 34 round 15: Reveal mount foot left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass34_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal mount foot cap left', 'local cinemaMountFootCapLeft = Instance.new("Frame")\ncinemaMountFootCapLeft.Name = "Reveal mount foot cap left"\ncinemaMountFootCapLeft.Position = UDim2.new(0, 2, 1, -4)\ncinemaMountFootCapLeft.Size = UDim2.fromOffset(2, 1)\ncinemaMountFootCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaMountFootCapLeft.BackgroundTransparency = 0.65\ncinemaMountFootCapLeft.BorderSizePixel = 0\ncinemaMountFootCapLeft.ZIndex = 40\ncinemaMountFootCapLeft.Parent = cinemaMount', 'cinemaMountFootLine.Parent = cinemaMount', 'local cinemaFootBand = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
