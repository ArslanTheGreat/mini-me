"""Pass 4 round 10: a soft dark stroke behind the reveal name keeps long names readable on the backdrop."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass4Round10(unittest.TestCase):
    def test_reveal_name_stroke(self) -> None:
        body = src()
        self.assertIn("cinemaName.TextColor3 = Color3.fromRGB(246, 240, 230)\ncinemaName.TextStrokeColor3 = Color3.fromRGB(8, 6, 10)\ncinemaName.TextStrokeTransparency = 0.35", body)
        self.assertLess(body.index("cinemaName.TextStrokeTransparency = 0.35"), body.index("cinemaName.TextWrapped = true"))
        self.assertLess(body.index("cinemaName.TextWrapped = true"), body.index("cinemaName.Parent = cinema"))
        self.assertEqual(body.count("cinemaName.TextStrokeColor3"), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
