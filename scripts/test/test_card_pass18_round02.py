"""Pass 18 round 2: selected lead cap on the binder card."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_lead_cap(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Lead cap"',
            '\t\t\t\t\tlocal leadCap = Instance.new("Frame")\n\t\t\t\t\tleadCap.Name = "Lead cap"\n\t\t\t\t\tleadCap.AnchorPoint = Vector2.new(0.5, 0)\n\t\t\t\t\tleadCap.Position = UDim2.new(0.5, 0, 0, 0)\n\t\t\t\t\tleadCap.Size = UDim2.new(1, -16, 0, 4)\n\t\t\t\t\tleadCap.BackgroundColor3 = Color3.fromRGB(246, 240, 230)\n\t\t\t\t\tleadCap.BackgroundTransparency = 0.15\n\t\t\t\t\tleadCap.BorderSizePixel = 0\n\t\t\t\t\tleadCap.ZIndex = 2\n\t\t\t\t\tleadCap.Parent = mount\n',
            'mountEdge.Transparency = 0.05', '\t\t\t\tlocal inner = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
