"""Pass 25 round 17: Reveal chip top rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip top rail', 'local chipRailTop = Instance.new("Frame")\nchipRailTop.Name = "Reveal chip top rail"\nchipRailTop.Position = UDim2.new(0, 8, 0, 2)\nchipRailTop.Size = UDim2.new(1, -16, 0, 1)\nchipRailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nchipRailTop.BackgroundTransparency = 0.7\nchipRailTop.BorderSizePixel = 0\nchipRailTop.ZIndex = 40\nchipRailTop.Parent = revealChip', 'chipStroke.Parent = revealChip', 'local function placeRevealChip()')


if __name__ == "__main__":
    unittest.main(verbosity=2)
