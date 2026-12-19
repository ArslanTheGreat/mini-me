"""Pass 23 round 16: Reveal mount foot line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal mount foot line', 'local cinemaMountFootLine = Instance.new("Frame")\ncinemaMountFootLine.Name = "Reveal mount foot line"\ncinemaMountFootLine.Position = UDim2.new(0, 4, 1, -4)\ncinemaMountFootLine.Size = UDim2.new(1, -8, 0, 1)\ncinemaMountFootLine.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaMountFootLine.BackgroundTransparency = 0.75\ncinemaMountFootLine.BorderSizePixel = 0\ncinemaMountFootLine.ZIndex = 40\ncinemaMountFootLine.Parent = cinemaMount\n', 'cinemaMountBase.Parent = cinemaMount\n', 'local cinemaFootBand = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
