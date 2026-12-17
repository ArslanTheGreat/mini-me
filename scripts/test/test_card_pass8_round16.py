"""Pass 8 round 16: awaitsPicture rejects a non-table girl before walking the pending list."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass8Round16(unittest.TestCase):
    def test_awaits_picture_type_guard(self) -> None:
        body = src()
        block = body[body.index("function CardArt.awaitsPicture(g)"):body.index("-- ---------------------------------------------------------------- the numbers, from the spec")]
        clean = (
            '\tif type(g) ~= "table" then\n'
            '\t\treturn false\n'
            '\tend'
        )
        self.assertIn(clean, block)
        self.assertLess(block.index(clean), block.index('if g == nil or CardArt.artId(g) ~= 0 then'))
        self.assertLess(block.index(clean), block.index("for _, id in ipairs(CardArt.PENDING) do"))
        self.assertEqual(block.count('type(g) ~= "table"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
