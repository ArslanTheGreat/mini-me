"""Pass 33 round 19: Edge mount foot end left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount foot end left', '\t\tlocal edgeMountFootEndLeft = Instance.new("Frame")\n\t\tedgeMountFootEndLeft.Name = "Edge mount foot end left"\n\t\tedgeMountFootEndLeft.Position = UDim2.new(0, 2, 1, -4)\n\t\tedgeMountFootEndLeft.Size = UDim2.fromOffset(2, 1)\n\t\tedgeMountFootEndLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountFootEndLeft.BackgroundTransparency = 0.75\n\t\tedgeMountFootEndLeft.BorderSizePixel = 0\n\t\tedgeMountFootEndLeft.ZIndex = 1\n\t\tedgeMountFootEndLeft.Parent = edgeMount', '\t\tedgeMountFootLine.Parent = edgeMount', '\t\tlocal edgeMountFootEndRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
