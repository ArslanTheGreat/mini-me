"""Pass 33 round 11: Back shadow corner top left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back shadow corner top left', '\tlocal backShadowCornerTopLeft = Instance.new("Frame")\n\tbackShadowCornerTopLeft.Name = "Back shadow corner top left"\n\tbackShadowCornerTopLeft.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackShadowCornerTopLeft.Position = UDim2.fromScale(0.08, 0.08)\n\tbackShadowCornerTopLeft.Size = UDim2.fromScale(0.03, 0.03)\n\tbackShadowCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\tbackShadowCornerTopLeft.BackgroundTransparency = 0.85\n\tbackShadowCornerTopLeft.BorderSizePixel = 0\n\tbackShadowCornerTopLeft.ZIndex = 0\n\tbackShadowCornerTopLeft.Parent = backShadow', '\tbackShadowRight.Parent = backShadow', '\tlocal backShadowCornerTopRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
