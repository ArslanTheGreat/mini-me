"""Pass 18 round 1: bold stone corner brackets on binder mounts."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_mount_bracket(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Mount bracket"',
            '\t\t\t\tfor _, bracket in ipairs({\n\t\t\t\t\t{ 0, 0, 16, 2 }, { 0, 0, 2, 16 },\n\t\t\t\t\t{ CardArt.W + 4 - 16, 0, 16, 2 }, { CardArt.W + 2, 0, 2, 16 },\n\t\t\t\t\t{ 0, CardArt.H + 2, 16, 2 }, { 0, CardArt.H + 4 - 16, 2, 16 },\n\t\t\t\t\t{ CardArt.W + 4 - 16, CardArt.H + 2, 16, 2 }, { CardArt.W + 2, CardArt.H + 4 - 16, 2, 16 },\n\t\t\t\t}) do\n\t\t\t\t\tlocal mountBracket = Instance.new("Frame")\n\t\t\t\t\tmountBracket.Name = "Mount bracket"\n\t\t\t\t\tmountBracket.Position = UDim2.fromOffset(bracket[1], bracket[2])\n\t\t\t\t\tmountBracket.Size = UDim2.fromOffset(bracket[3], bracket[4])\n\t\t\t\t\tmountBracket.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\t\tmountBracket.BackgroundTransparency = 0.4\n\t\t\t\t\tmountBracket.BorderSizePixel = 0\n\t\t\t\t\tmountBracket.ZIndex = 1\n\t\t\t\t\tmountBracket.Parent = mount\n\t\t\t\tend\n',
            'mountRight.Parent = mount', 'if leadId ~= nil and girl.id == leadId then')


if __name__ == "__main__":
    unittest.main(verbosity=2)
