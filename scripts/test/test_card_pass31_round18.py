"""Pass 31 round 18: Back shadow corner top right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back shadow corner top right', '\tlocal backShadowCornerTopRight = Instance.new("Frame")\n\tbackShadowCornerTopRight.Name = "Back shadow corner top right"\n\tbackShadowCornerTopRight.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackShadowCornerTopRight.Position = UDim2.fromScale(0.92, 0.08)\n\tbackShadowCornerTopRight.Size = UDim2.fromScale(0.03, 0.03)\n\tbackShadowCornerTopRight.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n\tbackShadowCornerTopRight.BackgroundTransparency = 0.85\n\tbackShadowCornerTopRight.BorderSizePixel = 0\n\tbackShadowCornerTopRight.ZIndex = 0\n\tbackShadowCornerTopRight.Parent = backShadow', 'backShadowRight.Parent = backShadow', 'local backDrop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
