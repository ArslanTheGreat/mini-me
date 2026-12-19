"""Pass 23 round 07: Page band edge cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page band edge cap', '\tlocal pageBandEdgeCap = frame(page, "Page band edge cap", UDim2.fromScale(0.044, 0.04), UDim2.fromScale(0.004, 0.005), Color3.fromRGB(186, 176, 158))\n\tpageBandEdgeCap.BackgroundTransparency = 0.45\n\tpageBandEdgeCap.ZIndex = 3\n', '\tlocal pageBandEdge = frame(page, "Page band edge", UDim2.fromScale(0.044, 0.04), UDim2.fromScale(0.004, 0.92), Color3.fromRGB(186, 176, 158))\n\tpageBandEdge.BackgroundTransparency = 0.45\n\tpageBandEdge.ZIndex = 3\n', '\tlocal pageBandEdgeFoot = frame(page, "Page band edge foot"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
