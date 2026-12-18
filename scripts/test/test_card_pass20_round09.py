"""Pass 20 round 9: Party edge mount right rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Edge mount side right"', '\t\tlocal edgeMountRight = Instance.new("Frame")\n\t\tedgeMountRight.Name = "Edge mount side right"\n\t\tedgeMountRight.Position = UDim2.new(1, -2, 0, 2)\n\t\tedgeMountRight.Size = UDim2.new(0, 1, 1, -4)\n\t\tedgeMountRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountRight.BackgroundTransparency = 0.7\n\t\tedgeMountRight.BorderSizePixel = 0\n\t\tedgeMountRight.ZIndex = 1\n\t\tedgeMountRight.Parent = edgeMount\n', 'edgeMountLeft.Name = "Edge mount side left"', '\t\tlocal inner = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
