"""Pass 11 round 18: a rejected detail target resets the detail title to CARD."""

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


class CardPass11Round18(unittest.TestCase):
    def test_detail_title_reset(self) -> None:
        body = src(CLIENT)
        clean = (
            '\t\tif detailTitle then\n'
            '\t\t\tdetailTitle.Text = "CARD"\n'
            '\t\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('\t\tdetailGirlId = nil'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\t\tif detail then\n\t\t\tdetail.Visible = false\n\t\tend'))
        self.assertEqual(body.count('if detailTitle then'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
