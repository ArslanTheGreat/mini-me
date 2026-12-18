"""Pass 31 round 17: Reveal chip corner bottom left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip corner bottom left', 'local chipCornerBottomLeft = Instance.new("Frame")\nchipCornerBottomLeft.Name = "Reveal chip corner bottom left"\nchipCornerBottomLeft.Position = UDim2.new(0, 6, 1, -10)\nchipCornerBottomLeft.Size = UDim2.fromOffset(2, 7)\nchipCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nchipCornerBottomLeft.BackgroundTransparency = 0.7\nchipCornerBottomLeft.BorderSizePixel = 0\nchipCornerBottomLeft.ZIndex = 40\nchipCornerBottomLeft.Parent = revealChip', 'chipCornerTopRight.Parent = revealChip', 'local chipCornerBottomRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
