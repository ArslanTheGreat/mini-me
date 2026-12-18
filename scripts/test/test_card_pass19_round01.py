"""Pass 19 round 1: the card text box gets a quiet top inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_text_box_top_inner_line(self) -> None:
        check_pin(self, ART, MAP_ART, '"Text box top"', '\tlocal textBoxTop = frame(root, "Text box top", UDim2.fromOffset(10, 107), UDim2.fromOffset(76, 1), Color3.fromRGB(186, 176, 158))\n\ttextBoxTop.BackgroundTransparency = 0.6\n\ttextBoxTop.ZIndex = 4', '\ttextBoxEdge.Parent = textBox\n', '\tlocal textBoxSide = frame(root, "Text box side"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
