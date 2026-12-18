"""Pass 22 round 06: Page band edge foot cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Page band edge foot"', '\tlocal pageBandEdgeFoot = frame(page, "Page band edge foot", UDim2.fromScale(0.044, 0.955), UDim2.fromScale(0.004, 0.005), Color3.fromRGB(186, 176, 158))\n\tpageBandEdgeFoot.BackgroundTransparency = 0.45\n\tpageBandEdgeFoot.ZIndex = 3\n', '\tpageBandEdge.ZIndex = 3\n', '\tlocal titleBar = frame(page, "Page title bar"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
