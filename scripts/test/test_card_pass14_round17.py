"""Pass 14 round 17: the reveal mount gets a quiet left side line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass14Round17(unittest.TestCase):
    def test_reveal_mount_left(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            'local cinemaMountLeft = Instance.new("Frame")\n'
            'cinemaMountLeft.Name = "Reveal mount left"\n'
            'cinemaMountLeft.Position = UDim2.new(0, 2, 0, 2)\n'
            'cinemaMountLeft.Size = UDim2.new(0, 1, 1, -4)\n'
            'cinemaMountLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n'
            'cinemaMountLeft.BackgroundTransparency = 0.7\n'
            'cinemaMountLeft.BorderSizePixel = 0\n'
            'cinemaMountLeft.ZIndex = 40\n'
            'cinemaMountLeft.Parent = cinemaMount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('cinemaMountBase.Parent = cinemaMount'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local cinemaCard = Instance.new("Frame")'))
        self.assertEqual(body.count('"Reveal mount left"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
