"""Pass 23 round 11: Description top corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description top corner right', '\tlocal sentenceCornerRight = frame(sentenceBox, "Description top corner right", UDim2.fromScale(0.945, 0.06), UDim2.fromScale(0.015, 0.06), FRAME_RIM)\n\tsentenceCornerRight.BackgroundTransparency = 0.7\n\tsentenceCornerRight.ZIndex = 2\n', '\tlocal sentenceRight = frame(sentenceBox, "Description right", UDim2.fromScale(0.945, 0.12), UDim2.fromScale(0.015, 0.76), FRAME_RIM)\n\tsentenceRight.BackgroundTransparency = 0.7\n\tsentenceRight.ZIndex = 2\n', '\tlocal sentenceAccent = frame(page, "Description accent"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
