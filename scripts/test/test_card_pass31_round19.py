"""Pass 31 round 19: Back drop side rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back drop side rail left', '\tlocal backDropSideLeft = Instance.new("Frame")\n\tbackDropSideLeft.Name = "Back drop side rail left"\n\tbackDropSideLeft.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackDropSideLeft.Position = UDim2.fromScale(0.066, 0.5)\n\tbackDropSideLeft.Size = UDim2.fromScale(0.012, 0.78)\n\tbackDropSideLeft.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n\tbackDropSideLeft.BackgroundTransparency = 0.85\n\tbackDropSideLeft.BorderSizePixel = 0\n\tbackDropSideLeft.ZIndex = 0\n\tbackDropSideLeft.Parent = backDrop', 'dropCorner.Parent = backDrop\n\tend', '\tlocal backDropSideRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
