"""Pass 5 round 7: a non-string name shows empty on the tap page heading, never a table address."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass5Round07(unittest.TestCase):
    def test_non_string_page_heading_empty(self) -> None:
        body = src()
        pinned = '\theading.Text = string.gsub(type(g.name) == "string" and g.name or tostring(g.name or ""), "%c+", " ")'
        clean = '\tif not (type(g.name) == "string") then heading.Text = "" end'
        self.assertIn(pinned, body)
        self.assertIn(pinned + "\n" + clean, body)
        self.assertLess(body.index(clean), body.index("local abilityName = abilityParts(g)"))
        self.assertEqual(body.count(clean), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
