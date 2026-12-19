"""Pass 18 round 8: full 2 px dark foot on binder mounts."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_mount_foot(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Mount foot"',
            '\t\t\t\tlocal mountFoot = Instance.new("Frame")\n\t\t\t\tmountFoot.Name = "Mount foot"\n\t\t\t\tmountFoot.Position = UDim2.fromOffset(2, CardArt.H + 2)\n\t\t\t\tmountFoot.Size = UDim2.fromOffset(CardArt.W, 2)\n\t\t\t\tmountFoot.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\n\t\t\t\tmountFoot.BackgroundTransparency = 0.15\n\t\t\t\tmountFoot.BorderSizePixel = 0\n\t\t\t\tmountFoot.ZIndex = 1\n\t\t\t\tmountFoot.Parent = mount\n',
            'mountBase.Parent = mount', 'local mountTop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
