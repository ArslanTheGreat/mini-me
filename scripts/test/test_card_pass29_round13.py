"""Pass 29 round 13: Reveal chip corner top left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip corner top left', """local chipCornerTopLeft = Instance.new("Frame")
chipCornerTopLeft.Name = "Reveal chip corner top left"
chipCornerTopLeft.Position = UDim2.fromOffset(6, 2)
chipCornerTopLeft.Size = UDim2.fromOffset(2, 8)
chipCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipCornerTopLeft.BackgroundTransparency = 0.7
chipCornerTopLeft.BorderSizePixel = 0
chipCornerTopLeft.ZIndex = 40
chipCornerTopLeft.Parent = revealChip""", 'chipRailRight.Parent = revealChip', '-- Round 16: on a narrow phone the chip sits under the FINAL bar')


if __name__ == "__main__":
    unittest.main(verbosity=2)
