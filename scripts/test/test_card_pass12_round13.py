"""Pass 12 round 13: the detail panel gets the same quiet stone bevel as the card frame."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass12Round13(unittest.TestCase):
    def test_detail_bevel(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            'local detailBevel = Instance.new("UIGradient")\n'
            'detailBevel.Name = "Detail bevel"\n'
            'detailBevel.Color = ColorSequence.new(Color3.fromRGB(62, 54, 48), Color3.fromRGB(43, 37, 33))\n'
            'detailBevel.Rotation = 90\n'
            'detailBevel.Parent = detailPanel'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('detailRim.Parent = detailPanel'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local detailInner = Instance.new("Frame")'))
        self.assertEqual(body.count('"Detail bevel"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
