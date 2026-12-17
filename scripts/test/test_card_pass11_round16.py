"""Pass 11 round 16: a grid card with a bad id does not attach a party tap."""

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


class CardPass11Round16(unittest.TestCase):
    def test_grid_tap_valid_id_guard(self) -> None:
        body = src(CLIENT)
        clean = (
            '\t\t\t\tif girl.met and girl.id ~= nil and not (type(girl.id) == "number" and (girl.id ~= girl.id or girl.id == math.huge or girl.id == -math.huge)) then'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('CardArt.draw(inner, CardArt.byId[girl.id] or girl, { met = girl.met, bond = CardArt.bondFraction(girl.bond) })'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\t\t\t\t\tlocal button = Instance.new("TextButton")'))
        self.assertEqual(body.count('if girl.met and girl.id ~= nil and not (type(girl.id) == "number"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
