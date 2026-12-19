"""Pass 18 round 15: full 2 px stone top band on the reveal cinema mount."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_reveal_top_band(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Reveal top band"',
            'local cinemaTopBand = Instance.new("Frame")\ncinemaTopBand.Name = "Reveal top band"\ncinemaTopBand.Position = UDim2.new(0, 2, 0, 0)\ncinemaTopBand.Size = UDim2.new(1, -4, 0, 2)\ncinemaTopBand.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaTopBand.BackgroundTransparency = 0.45\ncinemaTopBand.BorderSizePixel = 0\ncinemaTopBand.ZIndex = 40\ncinemaTopBand.Parent = cinemaMount\n',
            'cinemaMountTop.Parent = cinemaMount', 'local cinemaMountBase = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
