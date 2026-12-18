"""Pass 25 round 12: Edge mount corner bottom right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount corner bottom right', '\t\tlocal edgeMountCornerBottomRight = Instance.new("Frame")\n\t\tedgeMountCornerBottomRight.Name = "Edge mount corner bottom right"\n\t\tedgeMountCornerBottomRight.Position = UDim2.new(1, -2, 1, -2)\n\t\tedgeMountCornerBottomRight.Size = UDim2.new(0, 1, 0, 2)\n\t\tedgeMountCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountCornerBottomRight.BackgroundTransparency = 0.65\n\t\tedgeMountCornerBottomRight.BorderSizePixel = 0\n\t\tedgeMountCornerBottomRight.ZIndex = 1\n\t\tedgeMountCornerBottomRight.Parent = edgeMount', '\t\tedgeMountCornerBottomLeft.ZIndex = 1', '\t\tlocal inner = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
