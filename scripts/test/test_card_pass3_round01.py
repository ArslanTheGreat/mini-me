"""Pass 3 round 1: the floating card redraws when name, rarity, zone or art id changes."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass3Round01(unittest.TestCase):
    def test_billboard_signature_covers_card_fields(self) -> None:
        body = src()
        self.assertIn('local sig = tostring(girl.met) .. "|" .. tostring(girl.bond or 0)', body)
        for part in ('tostring(girl.name or "")', 'tostring(girl.rarity or "")',
                     'tostring(girl.zoneName or "")', 'tostring(CardArt.artId(girl))'):
            self.assertIn(part, body)
        self.assertEqual(body.count("CardArt.draw(holder"), 1)
        self.assertIn("if sig ~= c.sig then", body)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
