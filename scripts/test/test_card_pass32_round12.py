"""Pass 32 round 12: Edge mount foot right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount foot cap right', '\t\tlocal edgeMountFootCapRight = Instance.new("Frame")\n\t\tedgeMountFootCapRight.Name = "Edge mount foot cap right"\n\t\tedgeMountFootCapRight.Position = UDim2.new(1, -4, 1, -4)\n\t\tedgeMountFootCapRight.Size = UDim2.fromOffset(2, 1)\n\t\tedgeMountFootCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountFootCapRight.BackgroundTransparency = 0.60\n\t\tedgeMountFootCapRight.BorderSizePixel = 0\n\t\tedgeMountFootCapRight.ZIndex = 1\n\t\tedgeMountFootCapRight.Parent = edgeMount', 'edgeMountFootLine.Parent = edgeMount', 'local edgeMountLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
