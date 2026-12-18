"""Pass 34 round 11: Reveal foot band cap left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass34_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal foot band cap left', 'local cinemaFootBandCapLeft = Instance.new("Frame")\ncinemaFootBandCapLeft.Name = "Reveal foot band cap left"\ncinemaFootBandCapLeft.Position = UDim2.new(0, 1, 1, -2)\ncinemaFootBandCapLeft.Size = UDim2.fromOffset(1, 2)\ncinemaFootBandCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaFootBandCapLeft.BackgroundTransparency = 0.55\ncinemaFootBandCapLeft.BorderSizePixel = 0\ncinemaFootBandCapLeft.ZIndex = 40\ncinemaFootBandCapLeft.Parent = cinemaMount', 'cinemaFootBand.Parent = cinemaMount', 'local cinemaMountLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
