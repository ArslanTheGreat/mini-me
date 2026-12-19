"""Pass 13 round 18: the reveal mount gets a quiet top highlight line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass13Round18(unittest.TestCase):
    def test_reveal_mount_top(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            'local cinemaMountTop = Instance.new("Frame")\n'
            'cinemaMountTop.Name = "Reveal mount top"\n'
            'cinemaMountTop.Position = UDim2.fromOffset(2, 1)\n'
            'cinemaMountTop.Size = UDim2.new(1, -4, 0, 1)\n'
            'cinemaMountTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n'
            'cinemaMountTop.BackgroundTransparency = 0.65\n'
            'cinemaMountTop.BorderSizePixel = 0\n'
            'cinemaMountTop.ZIndex = 40\n'
            'cinemaMountTop.Parent = cinemaMount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("cinemaMountEdge.Parent = cinemaMount"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local cinemaCard = Instance.new("Frame")'))
        self.assertEqual(body.count('"Reveal mount top"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
