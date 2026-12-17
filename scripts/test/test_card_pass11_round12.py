"""Pass 11 round 12: the card detail title gets a quiet dark text stroke."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass11Round12(unittest.TestCase):
    def test_detail_title_stroke(self) -> None:
        body = src(CLIENT)
        clean = (
            'detailTitle.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)\n'
            'detailTitle.TextStrokeTransparency = 0.5'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('detailTitle.Text = "CARD"'), body.index(clean))
        self.assertLess(body.index(clean), body.index('detailTitle.TextTruncate = Enum.TextTruncate.AtEnd'))
        self.assertEqual(body.count('detailTitle.TextStrokeColor3'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
