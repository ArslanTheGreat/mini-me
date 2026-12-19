"""Pass 20 round 8: Party edge mount left rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Edge mount side left"', '\t\tlocal edgeMountLeft = Instance.new("Frame")\n\t\tedgeMountLeft.Name = "Edge mount side left"\n\t\tedgeMountLeft.Position = UDim2.new(0, 1, 0, 2)\n\t\tedgeMountLeft.Size = UDim2.new(0, 1, 1, -4)\n\t\tedgeMountLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountLeft.BackgroundTransparency = 0.7\n\t\tedgeMountLeft.BorderSizePixel = 0\n\t\tedgeMountLeft.ZIndex = 1\n\t\tedgeMountLeft.Parent = edgeMount\n', 'edgeMountFoot.Name = "Edge mount foot"', '\t\tlocal inner = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
