"""Pass 20 round 12: Back inset right side line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, '"Back inset side right"', '\tlocal backInsetRight = Instance.new("Frame")\n\tbackInsetRight.Name = "Back inset side right"\n\tbackInsetRight.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackInsetRight.Position = UDim2.fromScale(0.95, 0.5)\n\tbackInsetRight.Size = UDim2.fromScale(0.012, 0.78)\n\tbackInsetRight.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n\tbackInsetRight.BackgroundTransparency = 0.8\n\tbackInsetRight.BorderSizePixel = 0\n\tbackInsetRight.ZIndex = 0\n\tbackInsetRight.Parent = backInset\n', 'backInsetLeft.Name = "Back inset side left"', '\tlocal backMedallion = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
