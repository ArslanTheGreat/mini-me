"""Pass 26 round 19: Reveal chip side rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip side rail left', 'local chipRailLeft = Instance.new("Frame")\nchipRailLeft.Name = "Reveal chip side rail left"\nchipRailLeft.Position = UDim2.new(0, 6, 0, 10)\nchipRailLeft.Size = UDim2.new(0, 1, 1, -20)\nchipRailLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nchipRailLeft.BackgroundTransparency = 0.7\nchipRailLeft.BorderSizePixel = 0\nchipRailLeft.ZIndex = 40\nchipRailLeft.Parent = revealChip', 'chipRailBottom.ZIndex = 40', '-- Round 16: on a narrow phone the chip sits under the FINAL bar')


if __name__ == "__main__":
    unittest.main(verbosity=2)
