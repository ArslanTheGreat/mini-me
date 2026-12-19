"""Pass 30 round 09: Reveal name plate corner top left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal name plate corner top left', """local cinemaNameCornerTopLeft = Instance.new("Frame")
cinemaNameCornerTopLeft.Name = "Reveal name plate corner top left"
cinemaNameCornerTopLeft.Position = UDim2.fromOffset(2, 2)
cinemaNameCornerTopLeft.Size = UDim2.fromOffset(1, 1)
cinemaNameCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameCornerTopLeft.BackgroundTransparency = 0.75
cinemaNameCornerTopLeft.BorderSizePixel = 0
cinemaNameCornerTopLeft.ZIndex = 40
cinemaNameCornerTopLeft.Parent = cinemaNamePlate""", 'cinemaNameRailRight.Parent = cinemaNamePlate', 'local cinemaNameEdge = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
