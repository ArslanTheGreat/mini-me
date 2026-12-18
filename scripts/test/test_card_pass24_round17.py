"""Pass 24 round 17: Reveal line edge right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal line edge right', 'local cinemaLineEdgeRight = Instance.new("Frame")\ncinemaLineEdgeRight.Name = "Reveal line edge right"\ncinemaLineEdgeRight.Position = UDim2.new(1, -7, 0, 1)\ncinemaLineEdgeRight.Size = UDim2.new(0, 1, 0, 24)\ncinemaLineEdgeRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaLineEdgeRight.BackgroundTransparency = 0.65\ncinemaLineEdgeRight.BorderSizePixel = 0\ncinemaLineEdgeRight.ZIndex = 41\ncinemaLineEdgeRight.Parent = cinemaLinePlate', 'cinemaLineEdgeLeft.Parent = cinemaLinePlate', '-- Pass 126: the full-screen reveal')


if __name__ == "__main__":
    unittest.main(verbosity=2)
