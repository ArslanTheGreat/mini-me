"""Pass 24 round 12: Reveal mount side foot left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal mount side foot left', 'local cinemaMountSideFootLeft = Instance.new("Frame")\ncinemaMountSideFootLeft.Name = "Reveal mount side foot left"\ncinemaMountSideFootLeft.Position = UDim2.new(0, 2, 1, -3)\ncinemaMountSideFootLeft.Size = UDim2.new(0, 1, 0, 1)\ncinemaMountSideFootLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaMountSideFootLeft.BackgroundTransparency = 0.7\ncinemaMountSideFootLeft.BorderSizePixel = 0\ncinemaMountSideFootLeft.ZIndex = 40\ncinemaMountSideFootLeft.Parent = cinemaMount', 'cinemaMountRight.Parent = cinemaMount', 'local cinemaCard = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
