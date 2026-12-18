"""Pass 31 round 04: Edge mount lip right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount lip cap right', '\t\tlocal edgeMountLipCapRight = Instance.new("Frame")\n\t\tedgeMountLipCapRight.Name = "Edge mount lip cap right"\n\t\tedgeMountLipCapRight.Position = UDim2.new(1, -2, 0, 0)\n\t\tedgeMountLipCapRight.Size = UDim2.fromOffset(2, 2)\n\t\tedgeMountLipCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountLipCapRight.BackgroundTransparency = 0.50\n\t\tedgeMountLipCapRight.BorderSizePixel = 0\n\t\tedgeMountLipCapRight.ZIndex = 1\n\t\tedgeMountLipCapRight.Parent = edgeMount', 'edgeMountLip.Parent = edgeMount', 'local edgeMountBase = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
