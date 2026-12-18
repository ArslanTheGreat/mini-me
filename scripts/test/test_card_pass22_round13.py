"""Pass 22 round 13: Edge mount side foot right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Edge mount side foot right"', '\t\tlocal edgeMountSideFootRight = Instance.new("Frame")\n\t\tedgeMountSideFootRight.Name = "Edge mount side foot right"\n\t\tedgeMountSideFootRight.Position = UDim2.new(1, -2, 1, -3)\n\t\tedgeMountSideFootRight.Size = UDim2.new(0, 1, 0, 1)\n\t\tedgeMountSideFootRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountSideFootRight.BackgroundTransparency = 0.7\n\t\tedgeMountSideFootRight.BorderSizePixel = 0\n\t\tedgeMountSideFootRight.ZIndex = 1\n\t\tedgeMountSideFootRight.Parent = edgeMount\n', '\t\tedgeMountRight.Parent = edgeMount\n', '\t\tlocal inner = Instance.new("Frame")\n\t\tinner.Size = UDim2.fromScale(1, 1)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
