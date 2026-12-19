"""Pass 27 round 19: Reveal chip side rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip side rail right', 'local chipRailRight = Instance.new("Frame")\nchipRailRight.Name = "Reveal chip side rail right"\nchipRailRight.Position = UDim2.new(1, -7, 0, 10)\nchipRailRight.Size = UDim2.new(0, 1, 1, -20)\nchipRailRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nchipRailRight.BackgroundTransparency = 0.7\nchipRailRight.BorderSizePixel = 0\nchipRailRight.ZIndex = 40\nchipRailRight.Parent = revealChip', 'chipRailLeft.Parent = revealChip', '-- Round 16: on a narrow phone the chip sits under the FINAL bar')


if __name__ == "__main__":
    unittest.main(verbosity=2)
