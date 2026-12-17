"""Pass 4 round 17: huge finite level values cap at 999 on both the card face and the tap page."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round17(unittest.TestCase):
    def test_level_cap_999(self) -> None:
        body = src()
        pinned = "\tlocal level = math.max(1, math.floor(rawCount))"
        cap = "\tif level > 999 then level = 999 end"
        self.assertEqual(body.count(pinned), 2)
        self.assertEqual(body.count(pinned + "\n" + cap), 2)
        face = body.index("function CardArt.draw(parent, g, opts)")
        page = body.index("function CardArt.page(parent, g, opts)")
        first = body.index(pinned + "\n" + cap)
        second = body.index(pinned + "\n" + cap, first + 1)
        self.assertLess(face, first)
        self.assertLess(first, page)
        self.assertLess(page, second)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
