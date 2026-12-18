"""Pass 30 round 15: Reveal chip corner bottom left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip corner bottom left', """local chipCornerBottomLeft = Instance.new("Frame")
chipCornerBottomLeft.Name = "Reveal chip corner bottom left"
chipCornerBottomLeft.Position = UDim2.new(0, 6, 1, -10)
chipCornerBottomLeft.Size = UDim2.fromOffset(2, 7)
chipCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipCornerBottomLeft.BackgroundTransparency = 0.7
chipCornerBottomLeft.BorderSizePixel = 0
chipCornerBottomLeft.ZIndex = 40
chipCornerBottomLeft.Parent = revealChip""", 'chipCornerTopRight.Parent = revealChip', '-- Round 16: on a narrow phone the chip sits under the FINAL bar')


if __name__ == "__main__":
    unittest.main(verbosity=2)
