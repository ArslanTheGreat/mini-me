"""Pass 10 round 7: the collection page skips nil and NaN girl ids in its lookup write."""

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


class CardPass10Round07(unittest.TestCase):
    def test_by_id_nil_and_nan_guard(self) -> None:
        body = src(CLIENT)
        clean = (
            '\t\tif g.id ~= nil and not (type(g.id) == "number" and g.id ~= g.id) then\n'
            '\t\t\tbyId[g.id] = g\n'
            '\t\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('local byId = {}'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local metCount, total = 0, 0'))
        self.assertEqual(body.count('byId[g.id] = g'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
