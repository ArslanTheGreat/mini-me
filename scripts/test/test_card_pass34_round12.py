"""Pass 34 round 12: Reveal foot band cap right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass34_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal foot band cap right', 'local cinemaFootBandCapRight = Instance.new("Frame")\ncinemaFootBandCapRight.Name = "Reveal foot band cap right"\ncinemaFootBandCapRight.Position = UDim2.new(1, -2, 1, -2)\ncinemaFootBandCapRight.Size = UDim2.fromOffset(1, 2)\ncinemaFootBandCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaFootBandCapRight.BackgroundTransparency = 0.50\ncinemaFootBandCapRight.BorderSizePixel = 0\ncinemaFootBandCapRight.ZIndex = 40\ncinemaFootBandCapRight.Parent = cinemaMount', 'cinemaFootBand.Parent = cinemaMount', 'local cinemaMountLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
