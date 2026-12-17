"""Pass 9 round 7: safeRow also checks the short trim and eye row colour fields."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round07(unittest.TestCase):
    def test_safe_row_short_colour_fields(self) -> None:
        body = src()
        helper = body[body.index("function CardArt.safeRow(g)"):body.index("-- the page under a tapped card")]
        clean = 'local fields = { "clothColour", "cloth", "familyColour", "trimColour", "skinColour", "skin", "hairColour", "hair", "eyeColour", "trim", "eye" }'
        self.assertIn(clean, helper)
        self.assertIn('"clothColour", "cloth", "familyColour", "trimColour"', helper)
        self.assertEqual(helper.count("local fields ="), 1)
        self.assertIn('typeof(g[field]) ~= "Color3"', helper)
        self.assertIn("copy[field] = nil", helper)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
