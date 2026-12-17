"""Pass 5 round 9: a non-string heritage is skipped safely and string heritage cleans control characters."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass5Round09(unittest.TestCase):
    def test_page_heritage_guard_and_clean(self) -> None:
        body = src()
        start = body.index('if g.heritage and g.heritage ~= "" then')
        tail = body[start:]
        guard = '\t\tif type(g.heritage) ~= "string" then\n\t\t\treturn page\n\t\tend'
        clean = '\t\tlocal heritageText = string.gsub(g.heritage, "%c+", " ")'
        self.assertIn(guard, tail)
        self.assertIn(clean, tail)
        self.assertLess(tail.index(guard), tail.index('local heritageRule = frame(page, "Heritage rule"'))
        self.assertLess(tail.index(clean), tail.index('local heritageRule = frame(page, "Heritage rule"'))
        self.assertIn('\t\t\ttrimOf(g), heritageText)', tail)
        self.assertNotIn('\t\t\ttrimOf(g), g.heritage)', tail)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
