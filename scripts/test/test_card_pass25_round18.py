"""Pass 25 round 18: Reveal chip bottom rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip bottom rail', 'local chipRailBottom = Instance.new("Frame")\nchipRailBottom.Name = "Reveal chip bottom rail"\nchipRailBottom.Position = UDim2.new(0, 8, 1, -3)\nchipRailBottom.Size = UDim2.new(1, -16, 0, 1)\nchipRailBottom.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nchipRailBottom.BackgroundTransparency = 0.7\nchipRailBottom.BorderSizePixel = 0\nchipRailBottom.ZIndex = 40\nchipRailBottom.Parent = revealChip', 'chipRailTop.ZIndex = 40', 'local function placeRevealChip()')


if __name__ == "__main__":
    unittest.main(verbosity=2)
