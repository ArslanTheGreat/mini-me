"""Pass 18 round 18: dark ink core medallion on the companion card back."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_back_medallion(self) -> None:
        check_pin(self, COMP, MAP_COMP, '"Back medallion"',
            '\tlocal backMedallion = Instance.new("Frame")\n\tbackMedallion.Name = "Back medallion"\n\tbackMedallion.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackMedallion.Position = UDim2.fromScale(0.5, 0.5)\n\tbackMedallion.Size = UDim2.fromScale(0.32, 0.20)\n\tbackMedallion.BackgroundColor3 = Color3.fromRGB(26, 22, 20)\n\tbackMedallion.BackgroundTransparency = 0.25\n\tbackMedallion.BorderSizePixel = 0\n\tbackMedallion.ZIndex = 0\n\tbackMedallion.Parent = back\n',
            'backInsetFoot.Parent = backInset', 'for _, bracket in ipairs({')


if __name__ == "__main__":
    unittest.main(verbosity=2)
