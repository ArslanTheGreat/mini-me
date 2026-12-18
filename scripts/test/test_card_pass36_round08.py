"""Pass 36 round 18: Art header cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass36_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Art header cap right', '\tlocal artHeaderCapRight = frame(root, "Art header cap right", UDim2.fromOffset(90, 40), UDim2.fromOffset(1, 4), FRAME_RIM)\n\tartHeaderCapRight.BackgroundTransparency = 0.60\n\tartHeaderCapRight.ZIndex = 4', 'local artHeader = frame(root, "Art header"', 'local artFootBand = frame(root, "Art foot band"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
