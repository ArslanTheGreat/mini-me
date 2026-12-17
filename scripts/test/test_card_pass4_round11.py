"""Pass 4 round 11: the reveal hint line centres and truncates cleanly on narrow phones."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass4Round11(unittest.TestCase):
    def test_reveal_hint_line_narrow(self) -> None:
        body = src()
        self.assertIn("cinemaLine.Size = UDim2.new(1, -32, 0, 20)", body)
        self.assertIn("cinemaLine.TextXAlignment = Enum.TextXAlignment.Center", body)
        self.assertIn("cinemaLine.TextTruncate = Enum.TextTruncate.AtEnd", body)
        self.assertLess(body.index("cinemaLine.Text = \"her card is yours  -  tap to skip\""), body.index("cinemaLine.TextTruncate = Enum.TextTruncate.AtEnd"))
        self.assertLess(body.index("cinemaLine.TextTruncate = Enum.TextTruncate.AtEnd"), body.index("cinemaLine.Parent = cinema"))
        self.assertEqual(body.count("cinemaLine.TextXAlignment"), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
