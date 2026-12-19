"""Pass 18 round 6: bold stone band under the binder header."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_binder_band(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Binder band"',
            'local binderBand = Instance.new("Frame")\nbinderBand.Name = "Binder band"\nbinderBand.Position = UDim2.new(0, HudLayout.MARGIN, 0, 49)\nbinderBand.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, 2)\nbinderBand.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nbinderBand.BackgroundTransparency = 0.45\nbinderBand.BorderSizePixel = 0\nbinderBand.ZIndex = 31\nbinderBand.Parent = page\n',
            'binderRule.Parent = page', "-- Pass 3 round 5: the bag's CARDS page opens")


if __name__ == "__main__":
    unittest.main(verbosity=2)
