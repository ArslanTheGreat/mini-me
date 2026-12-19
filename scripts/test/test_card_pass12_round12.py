"""Pass 12 round 12: the detail card sleeve gets a quiet bottom base line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass12Round12(unittest.TestCase):
    def test_detail_mount_base(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            'local detailMountBase = Instance.new("Frame")\n'
            'detailMountBase.Name = "Detail mount base"\n'
            'detailMountBase.Position = UDim2.new(0, 2, 1, -2)\n'
            'detailMountBase.Size = UDim2.new(1, -4, 0, 1)\n'
            'detailMountBase.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\n'
            'detailMountBase.BackgroundTransparency = 0.55\n'
            'detailMountBase.BorderSizePixel = 0\n'
            'detailMountBase.ZIndex = 38\n'
            'detailMountBase.Parent = detailMount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('detailMountTop.Parent = detailMount'), body.index(clean))
        self.assertLess(body.index(clean), body.index('detailCard = Instance.new("Frame")'))
        self.assertEqual(body.count('"Detail mount base"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
