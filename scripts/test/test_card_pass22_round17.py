"""Pass 22 round 17: Reveal name edge bottom cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Reveal name edge bottom"', 'local cinemaNameEdgeBottom = Instance.new("Frame")\ncinemaNameEdgeBottom.Name = "Reveal name edge bottom"\ncinemaNameEdgeBottom.Position = UDim2.new(0, 12, 1, -39)\ncinemaNameEdgeBottom.Size = UDim2.new(1, -26, 0, 1)\ncinemaNameEdgeBottom.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaNameEdgeBottom.BackgroundTransparency = 0.55\ncinemaNameEdgeBottom.BorderSizePixel = 0\ncinemaNameEdgeBottom.ZIndex = 41\ncinemaNameEdgeBottom.Parent = cinema\n', 'cinemaNameEdgeTop.Parent = cinema\n', 'local cinemaLine = Instance.new("TextLabel")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
