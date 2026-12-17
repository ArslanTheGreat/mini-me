"""Pass 11 round 4: the binder card mount gets a quiet top highlight."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass11Round04(unittest.TestCase):
    def test_mount_top(self) -> None:
        body = src(CLIENT)
        clean = (
            '\t\t\t\tlocal mountTop = Instance.new("Frame")\n'
            '\t\t\t\tmountTop.Name = "Mount top"\n'
            '\t\t\t\tmountTop.Position = UDim2.fromOffset(2, 1)\n'
            '\t\t\t\tmountTop.Size = UDim2.fromOffset(CardArt.W, 1)\n'
            '\t\t\t\tmountTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n'
            '\t\t\t\tmountTop.BackgroundTransparency = 0.65\n'
            '\t\t\t\tmountTop.BorderSizePixel = 0\n'
            '\t\t\t\tmountTop.ZIndex = 1\n'
            '\t\t\t\tmountTop.Parent = mount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('mountBase.Parent = mount'), body.index(clean))
        self.assertLess(body.index(clean), body.index('if leadId ~= nil and girl.id == leadId then'))
        self.assertEqual(body.count('"Mount top"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
