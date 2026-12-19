"""Pass 33 round 07: Edge mount rail cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount rail cap left', '\t\tlocal edgeMountRailCapLeft = Instance.new("Frame")\n\t\tedgeMountRailCapLeft.Name = "Edge mount rail cap left"\n\t\tedgeMountRailCapLeft.Position = UDim2.fromOffset(8, 2)\n\t\tedgeMountRailCapLeft.Size = UDim2.fromOffset(2, 3)\n\t\tedgeMountRailCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountRailCapLeft.BackgroundTransparency = 0.65\n\t\tedgeMountRailCapLeft.BorderSizePixel = 0\n\t\tedgeMountRailCapLeft.ZIndex = 1\n\t\tedgeMountRailCapLeft.Parent = edgeMount', '\t\tedgeMountRailTop.Parent = edgeMount', '\t\tlocal edgeMountRailCapRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
