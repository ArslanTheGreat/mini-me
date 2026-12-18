"""Pass 21 round 16: Reveal name plate right edge."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Reveal name edge right"', 'local cinemaNameEdgeRight = Instance.new("Frame")\ncinemaNameEdgeRight.Name = "Reveal name edge right"\ncinemaNameEdgeRight.Position = UDim2.new(1, -14, 1, -116)\ncinemaNameEdgeRight.Size = UDim2.new(0, 2, 0, 78)\ncinemaNameEdgeRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaNameEdgeRight.BackgroundTransparency = 0.45\ncinemaNameEdgeRight.BorderSizePixel = 0\ncinemaNameEdgeRight.ZIndex = 41\ncinemaNameEdgeRight.Parent = cinema\n', 'local cinemaNameEdge = Instance.new("Frame")', 'local cinemaLine = Instance.new("TextLabel")')
