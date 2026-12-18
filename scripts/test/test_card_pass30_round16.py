"""Pass 30 round 16: Reveal chip corner bottom right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal chip corner bottom right', """local chipCornerBottomRight = Instance.new("Frame")
chipCornerBottomRight.Name = "Reveal chip corner bottom right"
chipCornerBottomRight.Position = UDim2.new(1, -8, 1, -10)
chipCornerBottomRight.Size = UDim2.fromOffset(2, 7)
chipCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipCornerBottomRight.BackgroundTransparency = 0.7
chipCornerBottomRight.BorderSizePixel = 0
chipCornerBottomRight.ZIndex = 40
chipCornerBottomRight.Parent = revealChip""", 'chipCornerBottomLeft.Parent = revealChip', '-- Round 16: on a narrow phone the chip sits under the FINAL bar')


if __name__ == "__main__":
    unittest.main(verbosity=2)
