"""Pass 5 round 2: an unknown rarity string shows ROUGH in the rarity row, matching the C rank fallback."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass5Round02(unittest.TestCase):
    def test_unknown_rarity_word_fallback(self) -> None:
        body = src()
        pinned = "\tlocal word = string.upper(rarityKey)"
        clean = '\tif not RANK[rarityKey] then\n\t\tword = "ROUGH"\n\tend'
        self.assertIn(pinned, body)
        self.assertIn(clean, body)
        self.assertLess(body.index(pinned), body.index(clean))
        self.assertLess(body.index(clean), body.index("local displayName = "))
        self.assertLess(body.index(clean), body.index('line(root, "Rarity"'))
        self.assertEqual(body.count(clean), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
