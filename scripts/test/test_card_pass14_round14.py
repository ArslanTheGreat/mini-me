"""Pass 14 round 14: family filter buttons get a dark text stroke so the label reads on both fills at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass14Round14(unittest.TestCase):
    def test_filter_text_stroke(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            '\tb.Text = label\n'
            '\tb.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)\n'
            '\tb.TextStrokeTransparency = 0.5'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('b.TextColor3 = Color3.fromRGB(214, 201, 176)'), body.index(clean))
        self.assertLess(body.index(clean), body.index('b.ZIndex = 32'))
        self.assertEqual(body.count('b.TextStrokeColor3'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
