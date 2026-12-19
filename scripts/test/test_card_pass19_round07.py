"""Pass 19 round 7: each party edge mount gets a dark foot."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_party_edge_mount_foot(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Edge mount foot"', '\t\tlocal edgeMountFoot = Instance.new("Frame")\n\t\tedgeMountFoot.Name = "Edge mount foot"\n\t\tedgeMountFoot.Position = UDim2.new(0, 2, 1, -2)\n\t\tedgeMountFoot.Size = UDim2.new(1, -4, 0, 2)\n\t\tedgeMountFoot.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\n\t\tedgeMountFoot.BackgroundTransparency = 0.15\n\t\tedgeMountFoot.BorderSizePixel = 0\n\t\tedgeMountFoot.ZIndex = 1\n\t\tedgeMountFoot.Parent = edgeMount', '\t\tedgeMountBase.Parent = edgeMount\n', '\t\tlocal inner = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
