"""Pass 19 round 6: each party edge mount gets a bold top lip."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_party_edge_mount_lip(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Edge mount lip"', '\t\tlocal edgeMountLip = Instance.new("Frame")\n\t\tedgeMountLip.Name = "Edge mount lip"\n\t\tedgeMountLip.Position = UDim2.fromOffset(2, 0)\n\t\tedgeMountLip.Size = UDim2.new(1, -4, 0, 2)\n\t\tedgeMountLip.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountLip.BackgroundTransparency = 0.45\n\t\tedgeMountLip.BorderSizePixel = 0\n\t\tedgeMountLip.ZIndex = 1\n\t\tedgeMountLip.Parent = edgeMount', '\t\tedgeMountTop.Parent = edgeMount\n', '\t\tlocal edgeMountBase = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
