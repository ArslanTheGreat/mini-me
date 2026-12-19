"""Pass 30 round 01: Edge mount rail top."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount rail top', """\t\tlocal edgeMountRailTop = Instance.new("Frame")
\t\tedgeMountRailTop.Name = "Edge mount rail top"
\t\tedgeMountRailTop.Position = UDim2.fromOffset(10, 3)
\t\tedgeMountRailTop.Size = UDim2.new(1, -20, 0, 1)
\t\tedgeMountRailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
\t\tedgeMountRailTop.BackgroundTransparency = 0.75
\t\tedgeMountRailTop.BorderSizePixel = 0
\t\tedgeMountRailTop.ZIndex = 1
\t\tedgeMountRailTop.Parent = edgeMount""", 'edgeMountTop.Parent = edgeMount', 'local edgeMountCornerTopLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
