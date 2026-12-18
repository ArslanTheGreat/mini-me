"""Pass 18 round 3: selected lead foot bar on the binder card."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_lead_foot(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Lead foot"',
            '\t\t\t\t\tlocal leadFoot = Instance.new("Frame")\n\t\t\t\t\tleadFoot.Name = "Lead foot"\n\t\t\t\t\tleadFoot.AnchorPoint = Vector2.new(0.5, 1)\n\t\t\t\t\tleadFoot.Position = UDim2.new(0.5, 0, 1, 0)\n\t\t\t\t\tleadFoot.Size = UDim2.new(1, -16, 0, 4)\n\t\t\t\t\tleadFoot.BackgroundColor3 = Color3.fromRGB(246, 240, 230)\n\t\t\t\t\tleadFoot.BackgroundTransparency = 0.2\n\t\t\t\t\tleadFoot.BorderSizePixel = 0\n\t\t\t\t\tleadFoot.ZIndex = 2\n\t\t\t\t\tleadFoot.Parent = mount\n',
            'leadCap.Parent = mount', '\t\t\t\tlocal inner = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
