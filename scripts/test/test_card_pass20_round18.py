"""Pass 20 round 18: Back spine top cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, '"Back spine top"', '\tlocal backSpineTop = Instance.new("Frame")\n\tbackSpineTop.Name = "Back spine top"\n\tbackSpineTop.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackSpineTop.Position = UDim2.fromScale(0.5, 0.04)\n\tbackSpineTop.Size = UDim2.fromScale(1, 0.03)\n\tbackSpineTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\tbackSpineTop.BackgroundTransparency = 0.55\n\tbackSpineTop.BorderSizePixel = 0\n\tbackSpineTop.ZIndex = 1\n\tbackSpineTop.Parent = backSpine\n', 'backSpine.Name = "Back spine line"', '\tlocal backInset = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
