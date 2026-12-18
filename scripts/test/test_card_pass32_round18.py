"""Pass 32 round 18: Back medallion side rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back medallion side rail right', '\tlocal backMedallionSideRight = Instance.new("Frame")\n\tbackMedallionSideRight.Name = "Back medallion side rail right"\n\tbackMedallionSideRight.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackMedallionSideRight.Position = UDim2.fromScale(0.63, 0.5)\n\tbackMedallionSideRight.Size = UDim2.fromScale(0.02, 0.64)\n\tbackMedallionSideRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\tbackMedallionSideRight.BackgroundTransparency = 0.55\n\tbackMedallionSideRight.BorderSizePixel = 0\n\tbackMedallionSideRight.ZIndex = 1\n\tbackMedallionSideRight.Parent = backMedallion', '\tbackMedallionSideLeft.Parent = backMedallion', '\tfor _, bracket in ipairs({')


if __name__ == "__main__":
    unittest.main(verbosity=2)
