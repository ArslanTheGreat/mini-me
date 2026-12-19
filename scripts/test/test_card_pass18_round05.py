"""Pass 18 round 5: selected family filter mark bar."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_filter_mark(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'mark.Name = "Filter mark"',
            '\tlocal mark = Instance.new("Frame")\n\tmark.Name = "Filter mark"\n\tmark.AnchorPoint = Vector2.new(0.5, 1)\n\tmark.Position = UDim2.new(0.5, 0, 1, -4)\n\tmark.Size = UDim2.new(1, -16, 0, 3)\n\tmark.BackgroundColor3 = Color3.fromRGB(246, 240, 230)\n\tmark.BackgroundTransparency = 0.2\n\tmark.BorderSizePixel = 0\n\tmark.Visible = (name == "ALL")\n\tmark.ZIndex = 33\n\tmark.Parent = b\n',
            'st.Parent = b', 'b.Activated:Connect(function()', extras=['\t\t\tlocal mark = fb:FindFirstChild("Filter mark")\n\t\t\tif mark then\n\t\t\t\tmark.Visible = (fname == familyFilter)\n\t\t\tend\n'])


if __name__ == "__main__":
    unittest.main(verbosity=2)
