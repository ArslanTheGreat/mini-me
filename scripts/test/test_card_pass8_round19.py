"""Pass 8 round 19: columns rejects a width that is not a string or number before tonumber."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass8Round19(unittest.TestCase):
    def test_columns_width_type_guard(self) -> None:
        body = src()
        block = body[body.index("function CardArt.columns(width, gap)"):body.index("local function frame(parent, name, pos, size, colour)")]
        clean = (
            '\tif type(width) ~= "string" and type(width) ~= "number" then\n'
            '\t\treturn 2\n'
            '\tend'
        )
        self.assertIn(clean, block)
        self.assertLess(block.index(clean), block.index("local w = tonumber(width)"))
        self.assertLess(block.index("local w = tonumber(width)"), block.index("local fit = math.floor((w + g) / (CardArt.W + g))"))
        self.assertEqual(block.count('type(width) ~= "string" and type(width) ~= "number"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
