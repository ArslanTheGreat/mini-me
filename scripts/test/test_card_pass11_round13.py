"""Pass 11 round 13: openDetail rejects invalid target ids before opening."""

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


class CardPass11Round13(unittest.TestCase):
    def test_detail_id_guard(self) -> None:
        body = src(CLIENT)
        clean = (
            '\tlocal id = type(girl) == "table" and girl.id or nil\n'
            '\tlocal idOk = type(id) == "string" or (type(id) == "number" and id == id and id ~= math.huge and id ~= -math.huge)\n'
            '\tif type(id) == "string" and (string.match(id, "%S") == nil or string.find(id, "%c")) then\n'
            '\t\tidOk = false\n'
            '\tend\n'
            '\tif type(girl) ~= "table" or id == nil or not idOk then'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('elseif type(target) == "string" or type(target) == "number" then\n\t\tgirl = girlById(target)\n\tend'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\t\tdetailGirlId = nil'))
        self.assertEqual(body.count('local idOk = type(id) == "string"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
