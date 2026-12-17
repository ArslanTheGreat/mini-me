"""Pass 8 round 15: a blank string name falls back to the id on the tap page heading."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass8Round15(unittest.TestCase):
    def test_page_blank_name_fallback(self) -> None:
        body = src()
        clean = (
            '\tif type(g.name) == "string" and not string.find(heading.Text, "%S") then\n'
            '\t\theading.Text = (type(g.id) == "string" or (type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge)) and tostring(g.id) or ""\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("heading.TextTruncate = Enum.TextTruncate.AtEnd"), body.index(clean))
        self.assertLess(body.index(clean), body.index("local abilityName = abilityParts(g)"))
        self.assertEqual(body.count('not string.find(heading.Text, "%S")'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
