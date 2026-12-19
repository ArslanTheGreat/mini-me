"""Pass 19 round 12: the companion back medallion gets a quiet top highlight."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_back_medallion_top_highlight(self) -> None:
        check_pin(self, COMP, MAP_COMP, '"Back medallion top"', '\tlocal backMedallionTop = Instance.new("Frame")\n\tbackMedallionTop.Name = "Back medallion top"\n\tbackMedallionTop.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackMedallionTop.Position = UDim2.fromScale(0.5, 0.18)\n\tbackMedallionTop.Size = UDim2.fromScale(0.3, 0.04)\n\tbackMedallionTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\tbackMedallionTop.BackgroundTransparency = 0.55\n\tbackMedallionTop.BorderSizePixel = 0\n\tbackMedallionTop.ZIndex = 1\n\tbackMedallionTop.Parent = backMedallion', '\tbackMedallionBar.Parent = backMedallion\n', '\tfor _, bracket in ipairs({')


if __name__ == "__main__":
    unittest.main(verbosity=2)
