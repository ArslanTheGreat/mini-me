"""Pass 18 round 4: bold stone tier header line in the binder."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_header_line_bold(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Header line bold"',
            '\t\t\tlocal headerBold = Instance.new("Frame")\n\t\t\theaderBold.Name = "Header line bold"\n\t\t\theaderBold.Position = UDim2.new(0, 0, 0, 20)\n\t\t\theaderBold.Size = UDim2.new(1, 0, 0, 2)\n\t\t\theaderBold.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\theaderBold.BackgroundTransparency = 0.45\n\t\t\theaderBold.BorderSizePixel = 0\n\t\t\theaderBold.ZIndex = 32\n\t\t\theaderBold.Parent = block\n',
            'headRule.Parent = block', 'local gridFrame = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
