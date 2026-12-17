"""Pass 5 round 8: the tap page ability sentence is a cleaned string, never a non-string or control characters."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass5Round08(unittest.TestCase):
    def test_page_sentence_clean_string(self) -> None:
        body = src()
        block = body[body.index("function CardArt.page(parent, g, opts)"):]
        self.assertIn('\tlocal sentenceRaw = type(g.ability) == "string" and g.ability or ""', block)
        self.assertIn('\tlocal sentenceText = string.gsub(sentenceRaw, "%c+", " ")', block)
        self.assertIn('\t\tColor3.fromRGB(228, 222, 212), sentenceText)', block)
        self.assertNotIn('\t\tColor3.fromRGB(228, 222, 212), g.ability)', block)
        self.assertLess(block.index("local sentenceRaw ="), block.index("local sentence = text"))
        self.assertEqual(block.count("sentenceText"), 2)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
