"""Pass 14 round 10: each binder card mount gets a quiet left side line to frame the sleeve at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass14Round10(unittest.TestCase):
    def test_mount_left(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            '\t\t\t\tlocal mountLeft = Instance.new("Frame")\n'
            '\t\t\t\tmountLeft.Name = "Mount left"\n'
            '\t\t\t\tmountLeft.Position = UDim2.new(0, 1, 0, 2)\n'
            '\t\t\t\tmountLeft.Size = UDim2.new(0, 1, 0, CardArt.H)\n'
            '\t\t\t\tmountLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n'
            '\t\t\t\tmountLeft.BackgroundTransparency = 0.7\n'
            '\t\t\t\tmountLeft.BorderSizePixel = 0\n'
            '\t\t\t\tmountLeft.ZIndex = 1\n'
            '\t\t\t\tmountLeft.Parent = mount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('mountTop.Parent = mount'), body.index(clean))
        self.assertLess(body.index(clean), body.index('if leadId ~= nil and girl.id == leadId then'))
        self.assertEqual(body.count('"Mount left"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
