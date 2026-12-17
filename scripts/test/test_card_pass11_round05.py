"""Pass 11 round 5: the card detail panel gets a quiet top line."""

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


class CardPass11Round05(unittest.TestCase):
    def test_detail_top(self) -> None:
        body = src(CLIENT)
        clean = (
            'local detailTop = Instance.new("Frame")\n'
            'detailTop.Name = "Detail top"\n'
            'detailTop.Position = UDim2.fromOffset(2, 2)\n'
            'detailTop.Size = UDim2.new(1, -4, 0, 1)\n'
            'detailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n'
            'detailTop.BackgroundTransparency = 0.6\n'
            'detailTop.BorderSizePixel = 0\n'
            'detailTop.ZIndex = 39\n'
            'detailTop.Parent = detailPanel'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('detailInnerLine.Parent = detailInner'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local detailTitle = Instance.new("TextLabel")'))
        self.assertEqual(body.count('"Detail top"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
