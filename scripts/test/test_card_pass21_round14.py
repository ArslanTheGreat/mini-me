"""Pass 21 round 14: Party edge mount foot inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Edge mount foot line"', '\t\tlocal edgeMountFootLine = Instance.new("Frame")\n\t\tedgeMountFootLine.Name = "Edge mount foot line"\n\t\tedgeMountFootLine.Position = UDim2.new(0, 4, 1, -4)\n\t\tedgeMountFootLine.Size = UDim2.new(1, -8, 0, 1)\n\t\tedgeMountFootLine.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountFootLine.BackgroundTransparency = 0.75\n\t\tedgeMountFootLine.BorderSizePixel = 0\n\t\tedgeMountFootLine.ZIndex = 1\n\t\tedgeMountFootLine.Parent = edgeMount\n', '\t\tlocal edgeMountFoot = Instance.new("Frame")', '\t\tlocal edgeMountLeft = Instance.new("Frame")')
