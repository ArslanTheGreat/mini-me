"""Pass 6 round 13: a space-only heritage does not draw an empty rule on the tap page."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass6Round13(unittest.TestCase):
    def test_blank_heritage_skipped(self) -> None:
        body = src()
        tail = body[body.index('if g.heritage and g.heritage ~= "" then'):]
        clean = (
            '\t\tlocal heritageText = string.gsub(g.heritage, "%c+", " ")\n'
            '\t\tif not string.find(heritageText, "%S") then\n'
            '\t\t\treturn page\n'
            '\t\tend'
        )
        self.assertIn(clean, tail)
        self.assertLess(tail.index(clean), tail.index('local heritageRule = frame(page, "Heritage rule"'))
        self.assertIn("trimOf(g), heritageText)", tail)
        self.assertEqual(body.count('string.find(heritageText, "%S")'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
