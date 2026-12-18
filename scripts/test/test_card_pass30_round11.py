"""Pass 30 round 11: Reveal name plate corner bottom left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal name plate corner bottom left', """local cinemaNameCornerBottomLeft = Instance.new("Frame")
cinemaNameCornerBottomLeft.Name = "Reveal name plate corner bottom left"
cinemaNameCornerBottomLeft.Position = UDim2.new(0, 2, 1, -3)
cinemaNameCornerBottomLeft.Size = UDim2.fromOffset(1, 1)
cinemaNameCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameCornerBottomLeft.BackgroundTransparency = 0.75
cinemaNameCornerBottomLeft.BorderSizePixel = 0
cinemaNameCornerBottomLeft.ZIndex = 40
cinemaNameCornerBottomLeft.Parent = cinemaNamePlate""", 'cinemaNameCornerTopRight.Parent = cinemaNamePlate', 'local cinemaNameEdge = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
