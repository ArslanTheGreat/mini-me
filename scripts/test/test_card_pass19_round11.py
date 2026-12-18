"""Pass 19 round 11: the reveal name plate gets a quiet stone edge."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_reveal_name_plate_edge(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Reveal name edge"', 'local cinemaNameEdge = Instance.new("Frame")\ncinemaNameEdge.Name = "Reveal name edge"\ncinemaNameEdge.Position = UDim2.new(0, 12, 1, -116)\ncinemaNameEdge.Size = UDim2.new(0, 2, 0, 78)\ncinemaNameEdge.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaNameEdge.BackgroundTransparency = 0.45\ncinemaNameEdge.BorderSizePixel = 0\ncinemaNameEdge.ZIndex = 41\ncinemaNameEdge.Parent = cinema', 'cinemaNamePlate.Parent = cinema\n', '\nlocal cinemaLine = Instance.new("TextLabel")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
