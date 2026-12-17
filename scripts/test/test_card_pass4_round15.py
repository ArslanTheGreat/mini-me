"""Pass 4 round 15: the tap page heading cleans control characters and non-string names."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round15(unittest.TestCase):
    def test_page_heading_clean(self) -> None:
        body = src()
        pinned = '\tlocal heading = text(page, "Name", { x = 0.09, y = 0.045, w = 0.82, h = 0.12 }, DISPLAY, PAGE_INK, g.name)'
        clean = '\theading.Text = string.gsub(type(g.name) == "string" and g.name or tostring(g.name or ""), "%c+", " ")'
        self.assertIn(pinned, body)
        self.assertIn(clean, body)
        self.assertIn("\theading.TextTruncate = Enum.TextTruncate.AtEnd", body)
        self.assertLess(body.index(pinned), body.index(clean))
        self.assertLess(body.index(clean), body.index("local abilityName = abilityParts(g)"))
        self.assertEqual(body.count(clean), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
