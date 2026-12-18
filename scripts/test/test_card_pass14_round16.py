"""Pass 14 round 16: the detail card mount gets a quiet right side line to close the sleeve frame."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass14Round16(unittest.TestCase):
    def test_detail_mount_right(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            'local detailMountRight = Instance.new("Frame")\n'
            'detailMountRight.Name = "Detail mount right"\n'
            'detailMountRight.Position = UDim2.new(1, -2, 0, 2)\n'
            'detailMountRight.Size = UDim2.new(0, 1, 1, -4)\n'
            'detailMountRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n'
            'detailMountRight.BackgroundTransparency = 0.7\n'
            'detailMountRight.BorderSizePixel = 0\n'
            'detailMountRight.ZIndex = 38\n'
            'detailMountRight.Parent = detailMount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('detailMountLeft.Parent = detailMount'), body.index(clean))
        self.assertLess(body.index(clean), body.index('detailCard = Instance.new("Frame")'))
        self.assertEqual(body.count('"Detail mount right"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
