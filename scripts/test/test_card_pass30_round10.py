"""Pass 30 round 10: Reveal name plate corner top right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal name plate corner top right', """local cinemaNameCornerTopRight = Instance.new("Frame")
cinemaNameCornerTopRight.Name = "Reveal name plate corner top right"
cinemaNameCornerTopRight.Position = UDim2.new(1, -3, 0, 2)
cinemaNameCornerTopRight.Size = UDim2.fromOffset(1, 1)
cinemaNameCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameCornerTopRight.BackgroundTransparency = 0.75
cinemaNameCornerTopRight.BorderSizePixel = 0
cinemaNameCornerTopRight.ZIndex = 40
cinemaNameCornerTopRight.Parent = cinemaNamePlate""", 'cinemaNameCornerTopLeft.Parent = cinemaNamePlate', 'local cinemaNameEdge = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
