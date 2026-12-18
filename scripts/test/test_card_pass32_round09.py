"""Pass 32 round 09: Edge mount lip cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount lip cap left', '\t\tlocal edgeMountLipCapLeft = Instance.new("Frame")\n\t\tedgeMountLipCapLeft.Name = "Edge mount lip cap left"\n\t\tedgeMountLipCapLeft.Position = UDim2.new(0, 1, 0, 0)\n\t\tedgeMountLipCapLeft.Size = UDim2.fromOffset(1, 2)\n\t\tedgeMountLipCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountLipCapLeft.BackgroundTransparency = 0.5\n\t\tedgeMountLipCapLeft.BorderSizePixel = 0\n\t\tedgeMountLipCapLeft.ZIndex = 1\n\t\tedgeMountLipCapLeft.Parent = edgeMount', '\t\tedgeMountLip.Parent = edgeMount', '\t\tlocal edgeMountLipCapRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
