"""Pass 60 round 06: refreshFilterStyles reapplies tier and family selected chip styles."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_filter_style_helper(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        helper = filter_styles_src(src)
        self.assertIn("for fname, fb in pairs(tierButtons) do", helper)
        self.assertIn("(fname == tierFilter) and FILTER_STONE or Color3.fromRGB(70, 62, 58)", helper)
        self.assertIn("local mark = fb:FindFirstChild(\"Tier mark\")", helper)
        self.assertIn("for fname, fb in pairs(filterButtons) do", helper)
        self.assertIn("stroke.Color = if fname == familyFilter then Color3.new(214 / 255, 201 / 255, 176 / 255) else Color3.fromRGB(70, 62, 58)", helper)
        self.assertIn("local filterFont = if fname == familyFilter then Enum.Font.BuilderSansBold else Enum.Font.BuilderSans", helper)
        self.assertIn("local filterFill = if fname == familyFilter then Color3.fromRGB(40, 34, 30) else Color3.fromRGB(26, 22, 26)", helper)
        self.assertIn("local mark = fb:FindFirstChild(\"Filter mark\")", helper)

if __name__ == "__main__":
    unittest.main(verbosity=2)
