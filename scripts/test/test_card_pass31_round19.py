"""Pass 31 round 19: Back shadow corner bottom left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back shadow corner bottom left', '\tlocal backShadowCornerBottomLeft = Instance.new("Frame")\n\tbackShadowCornerBottomLeft.Name = "Back shadow corner bottom left"\n\tbackShadowCornerBottomLeft.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackShadowCornerBottomLeft.Position = UDim2.fromScale(0.08, 0.92)\n\tbackShadowCornerBottomLeft.Size = UDim2.fromScale(0.03, 0.03)\n\tbackShadowCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n\tbackShadowCornerBottomLeft.BackgroundTransparency = 0.85\n\tbackShadowCornerBottomLeft.BorderSizePixel = 0\n\tbackShadowCornerBottomLeft.ZIndex = 0\n\tbackShadowCornerBottomLeft.Parent = backShadow', 'backShadowRight.Parent = backShadow', 'local backDrop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
