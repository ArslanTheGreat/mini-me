"""Pass 29 round 18: Page stat lip cap left and right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page stat lip cap left', """\tlocal statLipCapLeft = frame(statStrip, "Page stat lip cap left", UDim2.fromScale(0.03, 0.72), UDim2.fromScale(0.015, 0.12), Color3.fromRGB(186, 176, 158))
\tstatLipCapLeft.BackgroundTransparency = 0.55
\tstatLipCapLeft.ZIndex = 3
\tlocal statLipCapRight = frame(statStrip, "Page stat lip cap right", UDim2.fromScale(0.955, 0.72), UDim2.fromScale(0.015, 0.12), Color3.fromRGB(186, 176, 158))
\tstatLipCapRight.BackgroundTransparency = 0.55
\tstatLipCapRight.ZIndex = 3""", 'statLip.ZIndex = 3', 'local statRight = frame(statStrip, "Page stat right"')
        body = ART.read_text(encoding="utf-8")
        self.assertEqual(body.count("Page stat lip cap right"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
