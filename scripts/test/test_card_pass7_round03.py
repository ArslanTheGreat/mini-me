"""Pass 7 round 3: draw accepts level and bond only through safeNumber, never raw tonumber on a table."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass7Round03(unittest.TestCase):
    def test_draw_safe_number(self) -> None:
        body = src()
        helper = (
            "local function safeNumber(value)\n"
            "\tif type(value) == \"number\" then\n"
            "\t\treturn value\n"
            "\tend\n"
            "\tif type(value) == \"string\" then\n"
            "\t\treturn tonumber(value)\n"
            "\tend\n"
            "\treturn nil\n"
            "end"
        )
        self.assertIn(helper, body)
        self.assertLess(body.index("local function safeNumber(value)"), body.index("local function safeText(value)"))
        draw = body[body.index("function CardArt.draw(parent, g, opts)"):body.index("function CardArt.page(parent, g, opts)")]
        self.assertIn("\tlocal rawCount = safeNumber(opts.count) or safeNumber(g.level) or 0", draw)
        self.assertIn("\tlocal rawBond = safeNumber(opts.bond) or 0", draw)
        self.assertNotIn("local rawCount = tonumber(", draw)
        self.assertNotIn("local rawBond = tonumber(", draw)
        page = body[body.index("function CardArt.page(parent, g, opts)"):]
        self.assertIn("local rawCount = tonumber(opts.count) or tonumber(g.level) or 0", page)
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
