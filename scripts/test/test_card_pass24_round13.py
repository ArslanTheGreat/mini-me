"""Pass 24 round 13: Reveal mount side foot right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal mount side foot right', 'local cinemaMountSideFootRight = Instance.new("Frame")\ncinemaMountSideFootRight.Name = "Reveal mount side foot right"\ncinemaMountSideFootRight.Position = UDim2.new(1, -2, 1, -3)\ncinemaMountSideFootRight.Size = UDim2.new(0, 1, 0, 1)\ncinemaMountSideFootRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaMountSideFootRight.BackgroundTransparency = 0.7\ncinemaMountSideFootRight.BorderSizePixel = 0\ncinemaMountSideFootRight.ZIndex = 40\ncinemaMountSideFootRight.Parent = cinemaMount', 'cinemaMountSideFootLeft.Parent = cinemaMount', 'local cinemaCard = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
