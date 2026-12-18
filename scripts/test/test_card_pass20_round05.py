"""Pass 20 round 5: Ability pill base line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Page pill base"', '\tlocal pagePillBase = frame(pill, "Page pill base", UDim2.fromScale(0.05, 0.80), UDim2.fromScale(0.9, 0.12), FRAME_INK)\n\tpagePillBase.BackgroundTransparency = 0.55\n\tpagePillBase.ZIndex = 4\n', '\tlocal pagePillTop = frame(pill, "Page pill top",', '\tlocal pagePillEdge = frame(page, "Page pill edge",')


if __name__ == "__main__":
    unittest.main(verbosity=2)
