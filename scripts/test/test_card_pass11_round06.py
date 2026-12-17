"""Pass 11 round 6: the card detail header gets a quiet divider rule."""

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


class CardPass11Round06(unittest.TestCase):
    def test_detail_rule(self) -> None:
        body = src(CLIENT)
        clean = (
            'local detailRule = Instance.new("Frame")\n'
            'detailRule.Name = "Detail rule"\n'
            'detailRule.Position = UDim2.fromOffset(DETAIL_PAD, DETAIL_HEADER_H - 1)\n'
            'detailRule.Size = UDim2.new(1, -DETAIL_PAD * 2, 0, 1)\n'
            'detailRule.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\n'
            'detailRule.BackgroundTransparency = 0.55\n'
            'detailRule.BorderSizePixel = 0\n'
            'detailRule.ZIndex = 39\n'
            'detailRule.Parent = detailPanel'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('detailTitle.Parent = detailPanel'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local detailClose = CloseButton.make(detailPanel)'))
        self.assertEqual(body.count('"Detail rule"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
