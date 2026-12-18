"""Pass 34 round 10: Reveal top band cap right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass34_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal top band cap right', 'local cinemaTopBandCapRight = Instance.new("Frame")\ncinemaTopBandCapRight.Name = "Reveal top band cap right"\ncinemaTopBandCapRight.Position = UDim2.new(1, -2, 0, 0)\ncinemaTopBandCapRight.Size = UDim2.fromOffset(1, 2)\ncinemaTopBandCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaTopBandCapRight.BackgroundTransparency = 0.50\ncinemaTopBandCapRight.BorderSizePixel = 0\ncinemaTopBandCapRight.ZIndex = 40\ncinemaTopBandCapRight.Parent = cinemaMount', 'cinemaTopBand.Parent = cinemaMount', 'local cinemaMountBase = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
