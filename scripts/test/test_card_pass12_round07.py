"""Pass 12 round 7: count and hint move off gold to neutral stone."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass12Round07(unittest.TestCase):
    def test_count_and_hint_neutral_stone(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        self.assertIn('countLabel.TextColor3 = Color3.fromRGB(214, 201, 176)', body)
        self.assertIn('pageHint.TextColor3 = Color3.fromRGB(214, 201, 176)', body)
        self.assertEqual(body.count('countLabel.TextColor3'), 1)
        self.assertEqual(body.count('pageHint.TextColor3'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
