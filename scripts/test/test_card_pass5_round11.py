"""Pass 5 round 11: a shared bond fraction helper guards bad bond values in the party edge and collection grid."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def art() -> str:
    return ART.read_text(encoding="utf-8")


def client() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass5Round11(unittest.TestCase):
    def test_bond_fraction_helper(self) -> None:
        body = art()
        block = body[body.index("function CardArt.bondFraction(value)"):body.index("-- A fixed-size line:")]
        self.assertIn("\tlocal raw = tonumber(value) or 0", block)
        self.assertIn("\tif raw ~= raw or raw == math.huge or raw == -math.huge then\n\t\traw = 0\n\tend", block)
        self.assertIn("\treturn math.max(0, math.min(1, raw / 100))", block)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))

    def test_client_uses_bond_fraction(self) -> None:
        body = client()
        self.assertEqual(body.count("bond = CardArt.bondFraction(girl.bond)"), 2)
        self.assertNotIn("bond = (girl.bond or 0) / 100", body)
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        grid = body.split("function drawPageNow()", 1)[1].split("-- ---------------------------------------------------------------- the reveal cinematic", 1)[0]
        self.assertIn("CardArt.bondFraction(girl.bond)", draw)
        self.assertIn("CardArt.bondFraction(girl.bond)", grid)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
