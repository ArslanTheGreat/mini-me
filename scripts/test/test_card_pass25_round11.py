"""Pass 25 round 11: Edge mount corner bottom left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount corner bottom left', '\t\tlocal edgeMountCornerBottomLeft = Instance.new("Frame")\n\t\tedgeMountCornerBottomLeft.Name = "Edge mount corner bottom left"\n\t\tedgeMountCornerBottomLeft.Position = UDim2.new(0, 1, 1, -2)\n\t\tedgeMountCornerBottomLeft.Size = UDim2.new(0, 1, 0, 2)\n\t\tedgeMountCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountCornerBottomLeft.BackgroundTransparency = 0.65\n\t\tedgeMountCornerBottomLeft.BorderSizePixel = 0\n\t\tedgeMountCornerBottomLeft.ZIndex = 1\n\t\tedgeMountCornerBottomLeft.Parent = edgeMount', '\t\tedgeMountSideFootRight.Parent = edgeMount', '\t\tlocal inner = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
