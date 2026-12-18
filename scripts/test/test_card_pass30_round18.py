"""Pass 30 round 18: Reveal chip corner bottom right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip corner bottom right', 'local chipCornerBottomRight = Instance.new("Frame")\nchipCornerBottomRight.Name = "Reveal chip corner bottom right"\nchipCornerBottomRight.Position = UDim2.new(1, -8, 1, -10)\nchipCornerBottomRight.Size = UDim2.fromOffset(2, 7)\nchipCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nchipCornerBottomRight.BackgroundTransparency = 0.7\nchipCornerBottomRight.BorderSizePixel = 0\nchipCornerBottomRight.ZIndex = 40\nchipCornerBottomRight.Parent = revealChip', 'chipCornerBottomLeft.Parent = revealChip', '-- Round 16: on a narrow phone')


if __name__ == "__main__":
    unittest.main(verbosity=2)
