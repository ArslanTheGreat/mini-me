"""Pass 29 round 17: Page base cap left and right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page base cap left', """\tlocal pageBaseCapLeft = frame(page, "Page base cap left", UDim2.fromScale(0.057, 0.975), UDim2.fromScale(0.006, 0.018), FRAME_RIM)
\tpageBaseCapLeft.BackgroundTransparency = 0.5
\tpageBaseCapLeft.ZIndex = 3
\tlocal pageBaseCapRight = frame(page, "Page base cap right", UDim2.fromScale(0.937, 0.975), UDim2.fromScale(0.006, 0.018), FRAME_RIM)
\tpageBaseCapRight.BackgroundTransparency = 0.5
\tpageBaseCapRight.ZIndex = 3""", 'pageBaseEdge.ZIndex = 2', 'local pageTop = frame(page, "Page top"')
        body = ART.read_text(encoding="utf-8")
        self.assertEqual(body.count("Page base cap right"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
