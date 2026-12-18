"""Pass 33 round 14: Back shadow corner bottom right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back shadow corner bottom right', '\tlocal backShadowCornerBottomRight = Instance.new("Frame")\n\tbackShadowCornerBottomRight.Name = "Back shadow corner bottom right"\n\tbackShadowCornerBottomRight.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackShadowCornerBottomRight.Position = UDim2.fromScale(0.89, 0.91)\n\tbackShadowCornerBottomRight.Size = UDim2.fromScale(0.03, 0.03)\n\tbackShadowCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\tbackShadowCornerBottomRight.BackgroundTransparency = 0.85\n\tbackShadowCornerBottomRight.BorderSizePixel = 0\n\tbackShadowCornerBottomRight.ZIndex = 0\n\tbackShadowCornerBottomRight.Parent = backShadow', '\tbackShadowCornerBottomLeft.ZIndex = 0', '\tlocal backDrop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
