"""Pass 19 round 2: the card text box gets a quiet base inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_text_box_base_inner_line(self) -> None:
        check_pin(self, ART, MAP_ART, '"Text box base"', '\tlocal textBoxBase = frame(root, "Text box base", UDim2.fromOffset(10, 131), UDim2.fromOffset(76, 1), FRAME_INK)\n\ttextBoxBase.BackgroundTransparency = 0.5\n\ttextBoxBase.ZIndex = 4', '\ttextBoxRail.ZIndex = 4\n', '\tlocal abilityPlate = frame(root, "Ability plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
