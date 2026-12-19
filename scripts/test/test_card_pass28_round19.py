"""Pass 28 round 19: Header line caps left and right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Header line cap left', """			local headerCapLeft = Instance.new("Frame")
			headerCapLeft.Name = "Header line cap left"
			headerCapLeft.Position = UDim2.fromOffset(0, -1)
			headerCapLeft.Size = UDim2.fromOffset(3, 3)
			headerCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
			headerCapLeft.BackgroundTransparency = 0.55
			headerCapLeft.BorderSizePixel = 0
			headerCapLeft.ZIndex = 31
			headerCapLeft.Parent = headRule
			local headerCapRight = Instance.new("Frame")
			headerCapRight.Name = "Header line cap right"
			headerCapRight.Position = UDim2.new(1, -3, 0, -1)
			headerCapRight.Size = UDim2.fromOffset(3, 3)
			headerCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
			headerCapRight.BackgroundTransparency = 0.55
			headerCapRight.BorderSizePixel = 0
			headerCapRight.ZIndex = 31
			headerCapRight.Parent = headRule""", 'headerBold.Parent = block', 'local gridFrame = Instance.new("Frame")')
        body = CLIENT.read_text(encoding="utf-8")
        self.assertEqual(body.count("Header line cap right"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
