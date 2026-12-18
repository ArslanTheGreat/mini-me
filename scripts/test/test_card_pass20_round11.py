"""Pass 20 round 11: Back inset left side line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, '"Back inset side left"', '\tlocal backInsetLeft = Instance.new("Frame")\n\tbackInsetLeft.Name = "Back inset side left"\n\tbackInsetLeft.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackInsetLeft.Position = UDim2.fromScale(0.05, 0.5)\n\tbackInsetLeft.Size = UDim2.fromScale(0.012, 0.78)\n\tbackInsetLeft.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n\tbackInsetLeft.BackgroundTransparency = 0.8\n\tbackInsetLeft.BorderSizePixel = 0\n\tbackInsetLeft.ZIndex = 0\n\tbackInsetLeft.Parent = backInset\n', 'backInsetFoot.Name = "Back inset foot"', '\tlocal backMedallion = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
