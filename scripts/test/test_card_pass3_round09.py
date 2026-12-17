"""Pass 3 round 9: reveal name wraps to two lines and the chip widens with end truncation for long names."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass3Round09(unittest.TestCase):
    def test_reveal_long_name(self) -> None:
        body = src()
        self.assertIn("cinemaName.Position = UDim2.new(0, 16, 1, -112)", body)
        self.assertIn("cinemaName.Size = UDim2.new(1, -32, 0, 68)", body)
        self.assertIn("cinemaName.TextWrapped = true", body)
        self.assertIn("cinemaName.TextYAlignment = Enum.TextYAlignment.Bottom", body)
        self.assertIn("cinemaName.TextXAlignment = Enum.TextXAlignment.Center", body)
        self.assertIn("revealChip.Position = UDim2.new(1, -14, 1, -132)", body)
        self.assertIn("revealChip.Size = UDim2.fromOffset(220, 42)", body)
        self.assertIn("revealChip.TextTruncate = Enum.TextTruncate.AtEnd", body)
        self.assertNotIn("UDim2.fromOffset(196, 42)", body)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
