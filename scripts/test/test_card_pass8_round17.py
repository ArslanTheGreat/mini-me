"""Pass 8 round 17: cleanArtId rejects non-string, non-number values before tonumber."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass8Round17(unittest.TestCase):
    def test_clean_art_id_type_guard(self) -> None:
        body = src()
        block = body[body.index("local function cleanArtId(value)"):body.index("function CardArt.artId(g)")]
        clean = (
            '\tif type(value) ~= "string" and type(value) ~= "number" then\n'
            '\t\treturn 0\n'
            '\tend'
        )
        self.assertIn(clean, block)
        self.assertLess(block.index(clean), block.index("local id = tonumber(value)"))
        self.assertEqual(block.count('type(value) ~= "string" and type(value) ~= "number"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
