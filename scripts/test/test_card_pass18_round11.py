"""Pass 18 round 11: bold stone corner brackets on the detail card mount."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_detail_mount_bracket(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Detail mount bracket"',
            'for _, bracket in ipairs({\n\t{ UDim2.new(0, 0, 0, 0), UDim2.fromOffset(16, 2) },\n\t{ UDim2.new(0, 0, 0, 0), UDim2.fromOffset(2, 16) },\n\t{ UDim2.new(1, -16, 0, 0), UDim2.fromOffset(16, 2) },\n\t{ UDim2.new(1, -2, 0, 0), UDim2.fromOffset(2, 16) },\n\t{ UDim2.new(0, 0, 1, -2), UDim2.fromOffset(16, 2) },\n\t{ UDim2.new(0, 0, 1, -16), UDim2.fromOffset(2, 16) },\n\t{ UDim2.new(1, -16, 1, -2), UDim2.fromOffset(16, 2) },\n\t{ UDim2.new(1, -2, 1, -16), UDim2.fromOffset(2, 16) },\n}) do\n\tlocal detailBracket = Instance.new("Frame")\n\tdetailBracket.Name = "Detail mount bracket"\n\tdetailBracket.Position = bracket[1]\n\tdetailBracket.Size = bracket[2]\n\tdetailBracket.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\tdetailBracket.BackgroundTransparency = 0.35\n\tdetailBracket.BorderSizePixel = 0\n\tdetailBracket.ZIndex = 38\n\tdetailBracket.Parent = detailMount\nend\n',
            'detailMountRight.Parent = detailMount', 'detailCard = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
