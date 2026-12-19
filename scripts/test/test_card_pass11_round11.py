"""Pass 11 round 11: the card detail scroll starts at the top when a card opens."""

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


class CardPass11Round11(unittest.TestCase):
    def test_detail_scroll_reset(self) -> None:
        body = src(CLIENT)
        clean = (
            '\tdetailScroll.CanvasPosition = Vector2.zero'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('\tdetail.Visible = true'), body.index(clean))
        open_at = body.index('openDetail = function(target)')
        self.assertLess(body.index(clean), body.index('\tlayoutDetail()', open_at))
        self.assertEqual(body.count('detailScroll.CanvasPosition = Vector2.zero'), 2)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
