"""Pass 6 round 6: clothOf and trimOf fall back to stone colours when a row has no colour data."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass6Round06(unittest.TestCase):
    def test_cloth_trim_fallbacks(self) -> None:
        body = src()
        self.assertIn("local function clothOf(g)\n\treturn g.clothColour or g.cloth or g.familyColour or INK\nend", body)
        self.assertIn("local function trimOf(g)\n\treturn g.trimColour or g.familyColour or FRAME_RIM\nend", body)
        self.assertLess(body.index("local function clothOf(g)"), body.index("local function crest("))
        self.assertEqual(body.count("local function clothOf(g)"), 1)
        self.assertEqual(body.count("local function trimOf(g)"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
