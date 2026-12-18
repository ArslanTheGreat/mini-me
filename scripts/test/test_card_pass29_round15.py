"""Pass 29 round 15: Back shadow side rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back shadow side rail right', '\tlocal backShadowRight = Instance.new("Frame")\n\tbackShadowRight.Name = "Back shadow side rail right"\n\tbackShadowRight.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackShadowRight.Position = UDim2.fromScale(0.92, 0.5)\n\tbackShadowRight.Size = UDim2.fromScale(0.015, 0.82)\n\tbackShadowRight.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n\tbackShadowRight.BackgroundTransparency = 0.85\n\tbackShadowRight.BorderSizePixel = 0\n\tbackShadowRight.ZIndex = 0\n\tbackShadowRight.Parent = backShadow', 'backShadowLeft.Parent = backShadow', 'local backDrop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
