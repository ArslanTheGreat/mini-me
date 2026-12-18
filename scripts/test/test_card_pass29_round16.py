"""Pass 29 round 16: Back spine foot."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back spine foot', '\tlocal backSpineFoot = Instance.new("Frame")\n\tbackSpineFoot.Name = "Back spine foot"\n\tbackSpineFoot.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackSpineFoot.Position = UDim2.fromScale(0.5, 0.96)\n\tbackSpineFoot.Size = UDim2.fromScale(1, 0.03)\n\tbackSpineFoot.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\tbackSpineFoot.BackgroundTransparency = 0.6\n\tbackSpineFoot.BorderSizePixel = 0\n\tbackSpineFoot.ZIndex = 1\n\tbackSpineFoot.Parent = backSpine', 'backSpineTop.Parent = backSpine', 'local backInset = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
