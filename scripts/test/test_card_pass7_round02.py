"""Pass 7 round 2: tap page options with bad count or bond types fall back safely."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass7Round02(unittest.TestCase):
    def test_page_option_type_guard(self) -> None:
        body = src()
        page = body[body.index("function CardArt.page(parent, g, opts)"):]
        clean = (
            '\tif type(opts.count) ~= "number" and type(opts.count) ~= "string" then\n'
            '\t\topts = { count = nil, bond = opts.bond, met = opts.met }\n'
            '\tend\n'
            '\tif type(opts.bond) ~= "number" and type(opts.bond) ~= "string" then\n'
            '\t\topts = { count = opts.count, bond = nil, met = opts.met }\n'
            '\tend'
        )
        self.assertIn(clean, page)
        self.assertLess(page.index(clean), page.index("local rawCount = tonumber(opts.count) or tonumber(g.level) or 0"))
        self.assertLess(page.index(clean), page.index("local rawBond = tonumber(opts.bond) or 0"))
        self.assertEqual(body.count(clean), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
