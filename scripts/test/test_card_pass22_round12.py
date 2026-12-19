"""Pass 22 round 12: Edge mount side foot left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Edge mount side foot left"', '\t\tlocal edgeMountSideFootLeft = Instance.new("Frame")\n\t\tedgeMountSideFootLeft.Name = "Edge mount side foot left"\n\t\tedgeMountSideFootLeft.Position = UDim2.new(0, 1, 1, -3)\n\t\tedgeMountSideFootLeft.Size = UDim2.new(0, 1, 0, 1)\n\t\tedgeMountSideFootLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountSideFootLeft.BackgroundTransparency = 0.7\n\t\tedgeMountSideFootLeft.BorderSizePixel = 0\n\t\tedgeMountSideFootLeft.ZIndex = 1\n\t\tedgeMountSideFootLeft.Parent = edgeMount\n', '\t\tedgeMountLeft.Parent = edgeMount\n', '\t\tlocal edgeMountRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
