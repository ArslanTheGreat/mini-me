"""Pass 18 round 16: dark ink core behind the reveal cinema name."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_reveal_name_plate(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Reveal name plate"',
            'local cinemaNamePlate = Instance.new("Frame")\ncinemaNamePlate.Name = "Reveal name plate"\ncinemaNamePlate.Position = UDim2.new(0, 12, 1, -116)\ncinemaNamePlate.Size = UDim2.new(1, -24, 0, 78)\ncinemaNamePlate.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\ncinemaNamePlate.BackgroundTransparency = 0.35\ncinemaNamePlate.BorderSizePixel = 0\ncinemaNamePlate.ZIndex = 40\ncinemaNamePlate.Parent = cinema\n',
            'cinemaName.Parent = cinema', 'local cinemaLine = Instance.new("TextLabel")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
