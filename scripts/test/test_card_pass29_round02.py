"""Pass 29 round 02: Mount foot line."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount foot line', """\t\t\t\tlocal mountFootLine = Instance.new("Frame")
\t\t\t\tmountFootLine.Name = "Mount foot line"
\t\t\t\tmountFootLine.Position = UDim2.new(0, 4, 1, -4)
\t\t\t\tmountFootLine.Size = UDim2.new(1, -8, 0, 1)
\t\t\t\tmountFootLine.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
\t\t\t\tmountFootLine.BackgroundTransparency = 0.75
\t\t\t\tmountFootLine.BorderSizePixel = 0
\t\t\t\tmountFootLine.ZIndex = 1
\t\t\t\tmountFootLine.Parent = mount""", 'mountFoot.Parent = mount', 'local mountTop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
