"""Pass 18 round 17: dark ink core behind the reveal cinema tap line."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_reveal_line_plate(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Reveal line plate"',
            'local cinemaLinePlate = Instance.new("Frame")\ncinemaLinePlate.Name = "Reveal line plate"\ncinemaLinePlate.Position = UDim2.new(0, 12, 1, -48)\ncinemaLinePlate.Size = UDim2.new(1, -24, 0, 26)\ncinemaLinePlate.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\ncinemaLinePlate.BackgroundTransparency = 0.4\ncinemaLinePlate.BorderSizePixel = 0\ncinemaLinePlate.ZIndex = 40\ncinemaLinePlate.Parent = cinema\n',
            'cinemaLine.Parent = cinema', '-- Pass 126')


if __name__ == "__main__":
    unittest.main(verbosity=2)
