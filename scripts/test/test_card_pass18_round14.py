"""Pass 18 round 14: bold stone corner brackets on the reveal cinema mount."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_reveal_mount_bracket(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Reveal mount bracket"',
            'for _, bracket in ipairs({\n\t{ UDim2.new(0, 0, 0, 0), UDim2.fromOffset(18, 2) },\n\t{ UDim2.new(0, 0, 0, 0), UDim2.fromOffset(2, 18) },\n\t{ UDim2.new(1, -18, 0, 0), UDim2.fromOffset(18, 2) },\n\t{ UDim2.new(1, -2, 0, 0), UDim2.fromOffset(2, 18) },\n\t{ UDim2.new(0, 0, 1, -2), UDim2.fromOffset(18, 2) },\n\t{ UDim2.new(0, 0, 1, -18), UDim2.fromOffset(2, 18) },\n\t{ UDim2.new(1, -18, 1, -2), UDim2.fromOffset(18, 2) },\n\t{ UDim2.new(1, -2, 1, -18), UDim2.fromOffset(2, 18) },\n}) do\n\tlocal revealBracket = Instance.new("Frame")\n\trevealBracket.Name = "Reveal mount bracket"\n\trevealBracket.Position = bracket[1]\n\trevealBracket.Size = bracket[2]\n\trevealBracket.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\trevealBracket.BackgroundTransparency = 0.35\n\trevealBracket.BorderSizePixel = 0\n\trevealBracket.ZIndex = 40\n\trevealBracket.Parent = cinemaMount\nend\n',
            'cinemaMountRight.Parent = cinemaMount', 'local cinemaCard = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
