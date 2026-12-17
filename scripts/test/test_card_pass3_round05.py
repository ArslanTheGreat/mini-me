"""Pass 3 round 5: the collection scroll gets 12 px bottom padding so the last row clears the bar."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass3Round05(unittest.TestCase):
    def test_scroll_padding_bottom(self) -> None:
        body = src()
        self.assertIn("local scrollPad = Instance.new(\"UIPadding\")", body)
        self.assertIn("scrollPad.PaddingRight = UDim.new(0, 6)", body)
        self.assertIn("scrollPad.PaddingBottom = UDim.new(0, 12)", body)
        self.assertLess(body.index("scrollPad.PaddingRight = UDim.new(0, 6)"), body.index("scrollPad.PaddingBottom = UDim.new(0, 12)"))
        self.assertIn("scrollPad.Parent = scroll", body)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
