"""Pass 4 round 16: the tap page guards a non-string or NaN rarity key before the rank lookup."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round16(unittest.TestCase):
    def test_page_rarity_key_guard(self) -> None:
        body = src()
        old = "\tlocal rank = RANK[g.rarity] or RANK.Rough"
        new = (
            '\tlocal rarityKey = type(g.rarity) == "string" and g.rarity or "Rough"\n'
            "\tlocal rank = RANK[rarityKey] or RANK.Rough"
        )
        self.assertIn(new, body)
        self.assertNotIn(old, body)
        self.assertIn("function CardArt.page(parent, g, opts)", body)
        self.assertLess(body.index("function CardArt.page(parent, g, opts)"), body.index(new, body.index("function CardArt.page(parent, g, opts)")))
        self.assertLess(body.index(new, body.index("function CardArt.page(parent, g, opts)")), body.index('\tlocal page = frame(parent, "Page"'))
        self.assertIn('local rarityKey = type(g.rarity) == "string" and g.rarity or "Rough"\n\tlocal rank = RANK[rarityKey] or RANK.Rough\n\t-- pass 232:', body)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
