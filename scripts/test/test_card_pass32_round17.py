"""Pass 32 round 17: Back medallion side rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back medallion side rail left', '\tlocal backMedallionSideLeft = Instance.new("Frame")\n\tbackMedallionSideLeft.Name = "Back medallion side rail left"\n\tbackMedallionSideLeft.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackMedallionSideLeft.Position = UDim2.fromScale(0.35, 0.5)\n\tbackMedallionSideLeft.Size = UDim2.fromScale(0.02, 0.64)\n\tbackMedallionSideLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\tbackMedallionSideLeft.BackgroundTransparency = 0.55\n\tbackMedallionSideLeft.BorderSizePixel = 0\n\tbackMedallionSideLeft.ZIndex = 1\n\tbackMedallionSideLeft.Parent = backMedallion', '\tbackMedallionFoot.Parent = backMedallion', '\tlocal backMedallionSideRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
