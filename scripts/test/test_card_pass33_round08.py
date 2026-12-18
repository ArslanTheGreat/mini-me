"""Pass 33 round 08: Edge mount rail cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount rail cap right', '\t\tlocal edgeMountRailCapRight = Instance.new("Frame")\n\t\tedgeMountRailCapRight.Name = "Edge mount rail cap right"\n\t\tedgeMountRailCapRight.Position = UDim2.new(1, -10, 0, 2)\n\t\tedgeMountRailCapRight.Size = UDim2.fromOffset(2, 3)\n\t\tedgeMountRailCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountRailCapRight.BackgroundTransparency = 0.65\n\t\tedgeMountRailCapRight.BorderSizePixel = 0\n\t\tedgeMountRailCapRight.ZIndex = 1\n\t\tedgeMountRailCapRight.Parent = edgeMount', '\t\tedgeMountRailCapLeft.ZIndex = 1', '\t\tlocal edgeMountCornerTopLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
