"""Pass 9 round 8: the tap page heading falls back to a safe id when the name was not a string."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round08(unittest.TestCase):
    def test_page_heading_fallback(self) -> None:
        body = src()
        clean = (
            '\tif heading.Text == "" then\n'
            '\t\tlocal headingFallback = (type(g.id) == "string" or (type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge)) and tostring(g.id) or ""\n'
            '\t\tif headingFallback ~= "" then\n'
            '\t\t\theading.Text = headingFallback\n'
            '\t\tend\n'
            '\tend'
        )
        self.assertIn(clean, body)
        pass8 = (
            '\tif type(g.name) == "string" and not string.find(heading.Text, "%S") then\n'
            '\t\theading.Text = (type(g.id) == "string" or (type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge)) and tostring(g.id) or ""\n'
            '\tend'
        )
        self.assertIn(pass8, body)
        self.assertLess(body.index(pass8), body.index(clean))
        self.assertLess(body.index(clean), body.index("local abilityName = abilityParts(g)"))
        self.assertEqual(body.count("local headingFallback ="), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
