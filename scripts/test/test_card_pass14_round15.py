"""Pass 14 round 15: the detail card mount gets a quiet left side line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass14Round15(unittest.TestCase):
    def test_detail_mount_left(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            'local detailMountLeft = Instance.new("Frame")\n'
            'detailMountLeft.Name = "Detail mount left"\n'
            'detailMountLeft.Position = UDim2.new(0, 1, 0, 2)\n'
            'detailMountLeft.Size = UDim2.new(0, 1, 1, -4)\n'
            'detailMountLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n'
            'detailMountLeft.BackgroundTransparency = 0.7\n'
            'detailMountLeft.BorderSizePixel = 0\n'
            'detailMountLeft.ZIndex = 38\n'
            'detailMountLeft.Parent = detailMount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('detailMountBase.Parent = detailMount'), body.index(clean))
        self.assertLess(body.index(clean), body.index('detailCard = Instance.new("Frame")'))
        self.assertEqual(body.count('"Detail mount left"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
