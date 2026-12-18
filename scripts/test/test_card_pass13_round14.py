"""Pass 13 round 14: binder and detail scrollbars use neutral frame rim stone."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass13Round14(unittest.TestCase):
    def test_scrollbars_stone(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        self.assertEqual(body.count("ScrollBarImageColor3 = Color3.fromRGB(110, 103, 92)"), 3)
        self.assertNotIn("ScrollBarImageColor3 = Color3.fromRGB(120, 104, 88)", body)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
