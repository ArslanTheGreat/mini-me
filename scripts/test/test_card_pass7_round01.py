"""Pass 7 round 1: bondFraction rejects non-string, non-number values before tonumber."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass7Round01(unittest.TestCase):
    def test_bond_fraction_type_guard(self) -> None:
        body = src()
        block = body[body.index("function CardArt.bondFraction(value)"):body.index("-- A fixed-size line:")]
        clean = '\tif type(value) ~= "string" and type(value) ~= "number" then\n\t\treturn 0\n\tend'
        self.assertIn(clean, block)
        self.assertIn("\tlocal raw = tonumber(value) or 0", block)
        self.assertLess(block.index(clean), block.index("\tlocal raw = tonumber(value) or 0"))
        self.assertIn("\treturn math.max(0, math.min(1, raw / 100))", block)
        self.assertEqual(block.count(clean), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
