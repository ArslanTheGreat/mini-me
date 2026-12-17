"""Pass 3 round 8: the reveal card grows with a smooth ease-out curve, keeping the 0.45 s timing."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass3Round08(unittest.TestCase):
    def test_reveal_ease_out(self) -> None:
        body = src()
        self.assertIn("local grow = math.min(1, t / 0.45)\n\t\tgrow = 1 - (1 - grow) * (1 - grow)", body)
        self.assertIn("local growWidth = CINEMA_START_W + (CINEMA_FULL_W - CINEMA_START_W) * grow", body)
        self.assertIn("cinema.BackgroundTransparency = 0.85 - 0.7 * grow", body)
        self.assertIn("if t > 3 then", body)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
