"""Pass 11 round 3: the binder card mount gets a quiet base line."""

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


class CardPass11Round03(unittest.TestCase):
    def test_mount_base(self) -> None:
        body = src(CLIENT)
        clean = (
            '\t\t\t\tlocal mountBase = Instance.new("Frame")\n'
            '\t\t\t\tmountBase.Name = "Mount base"\n'
            '\t\t\t\tmountBase.Position = UDim2.fromOffset(2, CardArt.H + 2)\n'
            '\t\t\t\tmountBase.Size = UDim2.fromOffset(CardArt.W, 1)\n'
            '\t\t\t\tmountBase.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\n'
            '\t\t\t\tmountBase.BackgroundTransparency = 0.55\n'
            '\t\t\t\tmountBase.BorderSizePixel = 0\n'
            '\t\t\t\tmountBase.ZIndex = 1\n'
            '\t\t\t\tmountBase.Parent = mount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('mountEdge.Parent = mount'), body.index(clean))
        self.assertLess(body.index(clean), body.index('if leadId ~= nil and girl.id == leadId then'))
        self.assertEqual(body.count('"Mount base"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
