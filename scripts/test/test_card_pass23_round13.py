"""Pass 23 round 13: Edge mount corner top right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount corner top right', '\t\tlocal edgeMountCornerTopRight = Instance.new("Frame")\n\t\tedgeMountCornerTopRight.Name = "Edge mount corner top right"\n\t\tedgeMountCornerTopRight.Position = UDim2.new(1, -2, 0, 1)\n\t\tedgeMountCornerTopRight.Size = UDim2.fromOffset(1, 1)\n\t\tedgeMountCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountCornerTopRight.BackgroundTransparency = 0.65\n\t\tedgeMountCornerTopRight.BorderSizePixel = 0\n\t\tedgeMountCornerTopRight.ZIndex = 1\n\t\tedgeMountCornerTopRight.Parent = edgeMount\n', '\t\tedgeMountCornerTopLeft.Parent = edgeMount\n', '\t\tlocal edgeMountLip = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
