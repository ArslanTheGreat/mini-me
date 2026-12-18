"""Pass 29 round 14: Back shadow side rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back shadow side rail left', '\tlocal backShadowLeft = Instance.new("Frame")\n\tbackShadowLeft.Name = "Back shadow side rail left"\n\tbackShadowLeft.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackShadowLeft.Position = UDim2.fromScale(0.08, 0.5)\n\tbackShadowLeft.Size = UDim2.fromScale(0.015, 0.82)\n\tbackShadowLeft.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n\tbackShadowLeft.BackgroundTransparency = 0.85\n\tbackShadowLeft.BorderSizePixel = 0\n\tbackShadowLeft.ZIndex = 0\n\tbackShadowLeft.Parent = backShadow', 'backShadowTop.Parent = backShadow', 'local backShadowRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
