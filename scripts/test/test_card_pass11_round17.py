"""Pass 11 round 17: closing the card detail clears its stored girl id."""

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


class CardPass11Round17(unittest.TestCase):
    def test_detail_id_cleanup(self) -> None:
        body = src(CLIENT)
        clean = (
            'detailClose.Activated:Connect(function()\n'
            '\tdetail.Visible = false\n'
            '\tdetailGirlId = nil\n'
            'end)'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('detailClose.Name = "Detail close"'), body.index(clean))
        self.assertLess(body.index(clean), body.index('detailScroll = Instance.new("ScrollingFrame")'))
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
