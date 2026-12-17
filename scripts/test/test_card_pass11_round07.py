"""Pass 11 round 7: the card detail panel gets a quiet lower line."""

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


class CardPass11Round07(unittest.TestCase):
    def test_detail_foot(self) -> None:
        body = src(CLIENT)
        clean = (
            'local detailFoot = Instance.new("Frame")\n'
            'detailFoot.Name = "Detail foot"\n'
            'detailFoot.AnchorPoint = Vector2.new(0.5, 1)\n'
            'detailFoot.Position = UDim2.new(0.5, 0, 1, -4)\n'
            'detailFoot.Size = UDim2.new(1, -DETAIL_PAD * 2, 0, 1)\n'
            'detailFoot.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\n'
            'detailFoot.BackgroundTransparency = 0.6\n'
            'detailFoot.BorderSizePixel = 0\n'
            'detailFoot.ZIndex = 39\n'
            'detailFoot.Parent = detailPanel'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('detailRule.Parent = detailPanel'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local detailClose = CloseButton.make(detailPanel)'))
        self.assertEqual(body.count('"Detail foot"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
