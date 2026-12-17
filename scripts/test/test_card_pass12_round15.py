"""Pass 12 round 15: openDetail cleans state for a non-table row."""

from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass12Round15(unittest.TestCase):
    def test_detail_bad_row_cleanup(self) -> None:
        body = src(CLIENT)
        clean = '\tif type(row) ~= "table" then\n\t\tdetailGirlId = nil\n\t\tif detailTitle ~= nil then\n\t\t\tdetailTitle.Text = "CARD"\n\t\tend\n\t\tif detail then\n\t\t\tdetail.Visible = false\n\t\tend\n\t\treturn\n\tend'
        self.assertIn(clean, body)
        self.assertLess(body.index('\tlocal row = CardArt.byId[girl.id] or girl\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tdetailGirlId = girl.id'))
        self.assertEqual(body.count('if detailTitle ~= nil then'), 1)
        self.assertEqual(body.count('if detailTitle then'), 1)
        self.assertEqual(CLIENT.read_text(encoding='utf-8'), MAP_CLIENT.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
