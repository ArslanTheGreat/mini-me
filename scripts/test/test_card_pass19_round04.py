"""Pass 19 round 4: the ability pill gets a quiet top highlight."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_ability_pill_top_highlight(self) -> None:
        check_pin(self, ART, MAP_ART, '"Page pill top"', '\tlocal pagePillTop = frame(pill, "Page pill top", UDim2.fromScale(0.05, 0.1), UDim2.fromScale(0.9, 0.12), TITLE_HIGHLIGHT_INK)\n\tpagePillTop.BackgroundTransparency = 0.55\n\tpagePillTop.ZIndex = 4', '\tpillCore.ZIndex = 4\n', '\tlocal pagePillEdge = frame(page, "Page pill edge"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
