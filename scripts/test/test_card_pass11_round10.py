"""Pass 11 round 10: the card detail header shows the girl name with safe fallbacks."""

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


class CardPass11Round10(unittest.TestCase):
    def test_detail_title_name(self) -> None:
        body = src(CLIENT)
        clean = (
            '\tlocal detailName = type(girl.name) == "string" and string.gsub(girl.name, "%c+", " ") or ""\n'
            '\tif string.match(detailName, "%S") == nil then\n'
            '\t\tlocal detailFallback = (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id and girl.id ~= math.huge and girl.id ~= -math.huge)) and tostring(girl.id) or ""\n'
            '\t\tdetailName = string.gsub(detailFallback, "%c+", " ")\n'
            '\tend\n'
            '\tif string.match(detailName, "%S") == nil then\n'
            '\t\tdetailTitle.Text = "CARD"\n'
            '\telse\n'
            '\t\tdetailTitle.Text = "CARD - " .. detailName\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('\tdetailGirlId = girl.id\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tdetail.Visible = true'))
        self.assertEqual(body.count('detailTitle.Text = "CARD - " .. detailName'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
