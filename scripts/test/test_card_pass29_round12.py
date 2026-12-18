"""Pass 29 round 12: Reveal chip corner top left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip corner top left', 'local chipCornerTopLeft = Instance.new("Frame")\nchipCornerTopLeft.Name = "Reveal chip corner top left"\nchipCornerTopLeft.Position = UDim2.new(0, 6, 0, 2)\nchipCornerTopLeft.Size = UDim2.fromOffset(2, 2)\nchipCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nchipCornerTopLeft.BackgroundTransparency = 0.7\nchipCornerTopLeft.BorderSizePixel = 0\nchipCornerTopLeft.ZIndex = 40\nchipCornerTopLeft.Parent = revealChip', 'chipRailRight.Parent = revealChip', 'local chipCornerTopRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
