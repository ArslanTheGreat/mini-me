"""Pass 1 round 16: the reveal cinematic grows a card box that keeps the CardArt ratio.

Starts 150 px wide (218.75 tall) and grows to 264 px wide (385 tall) at 96 x 140; no old 150 x 225
or 260 x 390 box, and the grow step derives the height from the width through CardArt.H / W.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass1Round16(unittest.TestCase):
    def test_cinema_box_uses_cardart_aspect(self) -> None:
        body = src()
        self.assertIn("local CINEMA_START_W = 150", body)
        self.assertIn("local CINEMA_FULL_W = 264", body)
        self.assertIn("cinemaCard.Size = UDim2.new(0, CINEMA_START_W, 0, CINEMA_START_W * CardArt.H / CardArt.W)", body)
        self.assertIn("local growWidth = CINEMA_START_W + (CINEMA_FULL_W - CINEMA_START_W) * grow", body)
        self.assertIn("cinemaCard.Size = UDim2.new(0, growWidth, 0, growWidth * CardArt.H / CardArt.W)", body)
        for old in ("0, 150, 0, 225", "150 + 110 * grow", "225 + 165 * grow", "0, 260, 0, 390"):
            self.assertNotIn(old, body, "old fixed cinema box is gone: %s" % old)

    def test_reveal_timing_and_skip_stay(self) -> None:
        body = src()
        self.assertIn("local grow = math.min(1, t / 0.45)", body)
        self.assertIn("cinema.BackgroundTransparency = 0.85 - 0.7 * grow", body)
        self.assertIn("if t > 3 then", body)
        self.assertIn("Enum.KeyCode.Space", body)
        self.assertIn("cinemaCard:ClearAllChildren()", body)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
