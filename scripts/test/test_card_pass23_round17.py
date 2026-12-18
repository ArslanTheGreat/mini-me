"""Pass 23 round 17: Reveal line edge bottom."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal line edge bottom', 'local cinemaLineEdgeBottom = Instance.new("Frame")\ncinemaLineEdgeBottom.Name = "Reveal line edge bottom"\ncinemaLineEdgeBottom.Position = UDim2.fromOffset(6, 25)\ncinemaLineEdgeBottom.Size = UDim2.new(1, -12, 0, 1)\ncinemaLineEdgeBottom.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaLineEdgeBottom.BackgroundTransparency = 0.65\ncinemaLineEdgeBottom.BorderSizePixel = 0\ncinemaLineEdgeBottom.ZIndex = 41\ncinemaLineEdgeBottom.Parent = cinemaLinePlate\n', 'cinemaLineEdge.Parent = cinemaLinePlate\n', '-- Pass 126: the full-screen reveal')


if __name__ == "__main__":
    unittest.main(verbosity=2)
