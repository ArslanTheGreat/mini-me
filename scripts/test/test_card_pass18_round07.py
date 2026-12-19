"""Pass 18 round 7: full 2 px stone top lip on binder mounts."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_mount_lip(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Mount lip"',
            '\t\t\t\tlocal mountLip = Instance.new("Frame")\n\t\t\t\tmountLip.Name = "Mount lip"\n\t\t\t\tmountLip.Position = UDim2.fromOffset(2, 0)\n\t\t\t\tmountLip.Size = UDim2.fromOffset(CardArt.W, 2)\n\t\t\t\tmountLip.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountLip.BackgroundTransparency = 0.5\n\t\t\t\tmountLip.BorderSizePixel = 0\n\t\t\t\tmountLip.ZIndex = 1\n\t\t\t\tmountLip.Parent = mount\n',
            'mountTop.Parent = mount', 'local mountLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
