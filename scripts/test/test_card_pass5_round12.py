"""Pass 5 round 12: the billboard card draw uses the shared bond fraction guard too."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass5Round12(unittest.TestCase):
    def test_billboard_uses_bond_fraction(self) -> None:
        body = src()
        self.assertIn("CardArt.draw(holder, CardArt.liveRow(girl, CardArt.byId[girl.id]), { met = girl.met, bond = CardArt.bondFraction(girl.bond), count = girl.level })", body)
        self.assertNotIn("bond = (girl.bond or 0) / 100", body)
        self.assertIn('local sig = tostring(girl.met) .. "|" .. tostring(girl.bond or 0)', body)
        self.assertEqual(body.count("CardArt.bondFraction(girl.bond)"), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
