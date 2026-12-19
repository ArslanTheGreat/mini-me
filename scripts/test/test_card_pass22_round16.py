"""Pass 22 round 16: Reveal name edge top cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Reveal name edge top"', 'local cinemaNameEdgeTop = Instance.new("Frame")\ncinemaNameEdgeTop.Name = "Reveal name edge top"\ncinemaNameEdgeTop.Position = UDim2.new(0, 12, 1, -116)\ncinemaNameEdgeTop.Size = UDim2.new(1, -26, 0, 1)\ncinemaNameEdgeTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaNameEdgeTop.BackgroundTransparency = 0.55\ncinemaNameEdgeTop.BorderSizePixel = 0\ncinemaNameEdgeTop.ZIndex = 41\ncinemaNameEdgeTop.Parent = cinema\n', 'cinemaNameEdgeRight.Parent = cinema\n', 'local cinemaLine = Instance.new("TextLabel")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
