"""Pass 12 round 11: the detail card sleeve gets the binder mount top highlight."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass12Round11(unittest.TestCase):
    def test_detail_mount_top(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            'local detailMountTop = Instance.new("Frame")\n'
            'detailMountTop.Name = "Detail mount top"\n'
            'detailMountTop.Position = UDim2.fromOffset(2, 1)\n'
            'detailMountTop.Size = UDim2.new(1, -4, 0, 1)\n'
            'detailMountTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n'
            'detailMountTop.BackgroundTransparency = 0.65\n'
            'detailMountTop.BorderSizePixel = 0\n'
            'detailMountTop.ZIndex = 38\n'
            'detailMountTop.Parent = detailMount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('detailMountEdge.Parent = detailMount'), body.index(clean))
        self.assertLess(body.index(clean), body.index('detailCard = Instance.new("Frame")'))
        self.assertEqual(body.count('"Detail mount top"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
