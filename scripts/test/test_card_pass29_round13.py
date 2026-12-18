"""Pass 29 round 13: Reveal chip corner top right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip corner top right', 'local chipCornerTopRight = Instance.new("Frame")\nchipCornerTopRight.Name = "Reveal chip corner top right"\nchipCornerTopRight.Position = UDim2.new(1, -8, 0, 2)\nchipCornerTopRight.Size = UDim2.fromOffset(2, 2)\nchipCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nchipCornerTopRight.BackgroundTransparency = 0.7\nchipCornerTopRight.BorderSizePixel = 0\nchipCornerTopRight.ZIndex = 40\nchipCornerTopRight.Parent = revealChip', 'chipCornerTopLeft.Parent = revealChip', '-- Round 16: on a narrow phone the chip sits under the FINAL bar, clear of the field guide button.')


if __name__ == "__main__":
    unittest.main(verbosity=2)
