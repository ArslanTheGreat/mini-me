"""Pass 23 round 12: Edge mount corner top left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount corner top left', '\t\tlocal edgeMountCornerTopLeft = Instance.new("Frame")\n\t\tedgeMountCornerTopLeft.Name = "Edge mount corner top left"\n\t\tedgeMountCornerTopLeft.Position = UDim2.fromOffset(1, 1)\n\t\tedgeMountCornerTopLeft.Size = UDim2.fromOffset(1, 1)\n\t\tedgeMountCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountCornerTopLeft.BackgroundTransparency = 0.65\n\t\tedgeMountCornerTopLeft.BorderSizePixel = 0\n\t\tedgeMountCornerTopLeft.ZIndex = 1\n\t\tedgeMountCornerTopLeft.Parent = edgeMount\n', '\t\tedgeMountTop.Parent = edgeMount\n', '\t\tlocal edgeMountLip = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
