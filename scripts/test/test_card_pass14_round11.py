"""Pass 14 round 11: each binder card mount gets a quiet right side line to close the sleeve frame."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass14Round11(unittest.TestCase):
    def test_mount_right(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            '\t\t\t\tlocal mountRight = Instance.new("Frame")\n'
            '\t\t\t\tmountRight.Name = "Mount right"\n'
            '\t\t\t\tmountRight.Position = UDim2.new(1, -2, 0, 2)\n'
            '\t\t\t\tmountRight.Size = UDim2.new(0, 1, 0, CardArt.H)\n'
            '\t\t\t\tmountRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n'
            '\t\t\t\tmountRight.BackgroundTransparency = 0.7\n'
            '\t\t\t\tmountRight.BorderSizePixel = 0\n'
            '\t\t\t\tmountRight.ZIndex = 1\n'
            '\t\t\t\tmountRight.Parent = mount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('mountLeft.Parent = mount'), body.index(clean))
        self.assertLess(body.index(clean), body.index('if leadId ~= nil and girl.id == leadId then'))
        self.assertEqual(body.count('"Mount right"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
