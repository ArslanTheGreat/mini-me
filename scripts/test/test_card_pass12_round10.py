"""Pass 12 round 10: the detail header title takes two lines so a long CARD - name is not cut."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass12Round10(unittest.TestCase):
    def test_detail_title_wraps(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        self.assertIn('detailTitle.Position = UDim2.fromOffset(DETAIL_PAD, 4)', body)
        self.assertIn('detailTitle.Size = UDim2.new(1, -(DETAIL_PAD * 2 + CloseButton.W + CloseButton.INSET), 0, 27)', body)
        clean = 'detailTitle.TextWrapped = true\n'
        self.assertIn(clean, body)
        self.assertLess(body.index('detailTitle.TextTruncate = Enum.TextTruncate.AtEnd'), body.index(clean))
        self.assertLess(body.index(clean), body.index('detailTitle.ZIndex = 39'))
        self.assertEqual(body.count('detailTitle.TextWrapped'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
