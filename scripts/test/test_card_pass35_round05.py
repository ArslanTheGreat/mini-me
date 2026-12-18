"""Pass 35 round 09: Reveal top band cap left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass35_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal top band cap left', 'local cinemaTopBandCapLeft = Instance.new("Frame")\ncinemaTopBandCapLeft.Name = "Reveal top band cap left"\ncinemaTopBandCapLeft.Position = UDim2.fromOffset(1, 0)\ncinemaTopBandCapLeft.Size = UDim2.fromOffset(1, 2)\ncinemaTopBandCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaTopBandCapLeft.BackgroundTransparency = 0.55\ncinemaTopBandCapLeft.BorderSizePixel = 0\ncinemaTopBandCapLeft.ZIndex = 40\ncinemaTopBandCapLeft.Parent = cinemaMount', 'cinemaTopBand.Parent = cinemaMount', 'local cinemaMountBase = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
