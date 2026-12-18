"""Pass 29 round 12: Reveal name plate corner bottom right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal name plate corner bottom right', """local cinemaNameCornerBottomRight = Instance.new("Frame")
cinemaNameCornerBottomRight.Name = "Reveal name plate corner bottom right"
cinemaNameCornerBottomRight.Position = UDim2.new(1, -3, 1, -3)
cinemaNameCornerBottomRight.Size = UDim2.fromOffset(1, 1)
cinemaNameCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameCornerBottomRight.BackgroundTransparency = 0.75
cinemaNameCornerBottomRight.BorderSizePixel = 0
cinemaNameCornerBottomRight.ZIndex = 40
cinemaNameCornerBottomRight.Parent = cinemaNamePlate""", 'cinemaNameCornerBottomLeft.Parent = cinemaNamePlate', 'local cinemaNameEdge = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
