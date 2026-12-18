"""Pass 29 round 14: Reveal chip corner top right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip corner top right', """local chipCornerTopRight = Instance.new("Frame")
chipCornerTopRight.Name = "Reveal chip corner top right"
chipCornerTopRight.Position = UDim2.new(1, -8, 0, 2)
chipCornerTopRight.Size = UDim2.fromOffset(2, 8)
chipCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipCornerTopRight.BackgroundTransparency = 0.7
chipCornerTopRight.BorderSizePixel = 0
chipCornerTopRight.ZIndex = 40
chipCornerTopRight.Parent = revealChip""", 'chipCornerTopLeft.Parent = revealChip', '-- Round 16: on a narrow phone the chip sits under the FINAL bar')


if __name__ == "__main__":
    unittest.main(verbosity=2)
