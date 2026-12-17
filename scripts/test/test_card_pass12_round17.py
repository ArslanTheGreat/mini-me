"""Pass 12 round 17: edge card tap ignores a bad girl id."""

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


class CardPass12Round17(unittest.TestCase):
    def test_edge_tap_valid_id_guard(self) -> None:
        body = src(CLIENT)
        clean = '\t\t\tif not (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id and girl.id ~= math.huge and girl.id ~= -math.huge)) then\n\t\t\t\treturn\n\t\t\tend'
        self.assertIn(clean, body)
        self.assertLess(body.index('\t\tbutton.Activated:Connect(function()\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\t\t\tlocal list = table.clone(type(state.party) == "table" and state.party or {})'))
        self.assertEqual(body.count('if not (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id'), 1)
        self.assertEqual(CLIENT.read_text(encoding='utf-8'), MAP_CLIENT.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
