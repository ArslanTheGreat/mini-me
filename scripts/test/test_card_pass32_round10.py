"""Pass 32 round 10: Edge mount lip cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount lip cap right', '\t\tlocal edgeMountLipCapRight = Instance.new("Frame")\n\t\tedgeMountLipCapRight.Name = "Edge mount lip cap right"\n\t\tedgeMountLipCapRight.Position = UDim2.new(1, -2, 0, 0)\n\t\tedgeMountLipCapRight.Size = UDim2.fromOffset(1, 2)\n\t\tedgeMountLipCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountLipCapRight.BackgroundTransparency = 0.5\n\t\tedgeMountLipCapRight.BorderSizePixel = 0\n\t\tedgeMountLipCapRight.ZIndex = 1\n\t\tedgeMountLipCapRight.Parent = edgeMount', '\t\tedgeMountLipCapLeft.ZIndex = 1', '\t\tlocal edgeMountBase = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
