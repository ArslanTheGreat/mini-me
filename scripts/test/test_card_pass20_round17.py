"""Pass 20 round 17: Reveal line plate inner edge."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Reveal line edge"', 'local cinemaLineEdge = Instance.new("Frame")\ncinemaLineEdge.Name = "Reveal line edge"\ncinemaLineEdge.Position = UDim2.fromOffset(6, 0)\ncinemaLineEdge.Size = UDim2.new(1, -12, 0, 1)\ncinemaLineEdge.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaLineEdge.BackgroundTransparency = 0.6\ncinemaLineEdge.BorderSizePixel = 0\ncinemaLineEdge.ZIndex = 41\ncinemaLineEdge.Parent = cinemaLinePlate\n', 'cinemaLinePlate.Name = "Reveal line plate"', 'local revealChip = Instance.new("TextButton")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
