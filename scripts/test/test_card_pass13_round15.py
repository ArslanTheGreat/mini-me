"""Pass 13 round 15: binder count and hint get a dark text stroke so they read on the page gradient."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass13Round15(unittest.TestCase):
    def test_count_hint_strokes(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        count = (
            'countLabel.TextColor3 = Color3.fromRGB(214, 201, 176)\n'
            'countLabel.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)\n'
            'countLabel.TextStrokeTransparency = 0.5'
        )
        hint = (
            'pageHint.TextColor3 = Color3.fromRGB(214, 201, 176)\n'
            'pageHint.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)\n'
            'pageHint.TextStrokeTransparency = 0.5'
        )
        self.assertIn(count, body)
        self.assertIn(hint, body)
        self.assertEqual(body.count('countLabel.TextStrokeColor3'), 1)
        self.assertEqual(body.count('pageHint.TextStrokeColor3'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
