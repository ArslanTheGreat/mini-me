"""Pass 29 round 19: Page title lip cap left and right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page title lip cap left', """\tlocal pageTitleLipCapLeft = frame(page, "Page title lip cap left", UDim2.fromScale(0.060, 0.144), UDim2.fromScale(0.010, 0.020), Color3.fromRGB(186, 176, 158))
\tpageTitleLipCapLeft.BackgroundTransparency = 0.5
\tpageTitleLipCapLeft.ZIndex = 2
\tlocal pageTitleLipCapRight = frame(page, "Page title lip cap right", UDim2.fromScale(0.930, 0.144), UDim2.fromScale(0.010, 0.020), Color3.fromRGB(186, 176, 158))
\tpageTitleLipCapRight.BackgroundTransparency = 0.5
\tpageTitleLipCapRight.ZIndex = 2""", 'pageTitleLip.ZIndex = 2', 'local pageTitleAccent = frame(page, "Page title accent"')
        body = ART.read_text(encoding="utf-8")
        self.assertEqual(body.count("Page title lip cap right"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
