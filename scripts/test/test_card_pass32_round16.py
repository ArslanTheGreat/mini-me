"""Pass 32 round 16: Reveal mount foot right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal mount foot cap right', 'local cinemaMountFootCapRight = Instance.new("Frame")\ncinemaMountFootCapRight.Name = "Reveal mount foot cap right"\ncinemaMountFootCapRight.Position = UDim2.new(1, -4, 1, -4)\ncinemaMountFootCapRight.Size = UDim2.fromOffset(2, 1)\ncinemaMountFootCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaMountFootCapRight.BackgroundTransparency = 0.60\ncinemaMountFootCapRight.BorderSizePixel = 0\ncinemaMountFootCapRight.ZIndex = 40\ncinemaMountFootCapRight.Parent = cinemaMount', 'cinemaMountFootLine.Parent = cinemaMount', 'local cinemaFootBand = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
