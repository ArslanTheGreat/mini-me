"""Pass 5 round 18: the reveal name truncates at the end so a three-line name cannot overflow the fixed 68 px box."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass5Round18(unittest.TestCase):
    def test_reveal_name_end_truncation(self) -> None:
        body = src()
        clean = "cinemaName.TextWrapped = true\ncinemaName.TextTruncate = Enum.TextTruncate.AtEnd"
        self.assertIn(clean, body)
        self.assertLess(body.index(clean), body.index("cinemaName.TextXAlignment = Enum.TextXAlignment.Center"))
        self.assertLess(body.index(clean), body.index("cinemaName.Parent = cinema"))
        self.assertEqual(body.count("cinemaName.TextTruncate"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
