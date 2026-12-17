"""Pass 8 round 14: bad colour fields in a girl row become nil on a copy before draw or page."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass8Round14(unittest.TestCase):
    def test_safe_row_colour_copy(self) -> None:
        body = src()
        self.assertIn("function CardArt.safeRow(g)", body)
        helper = body[body.index("function CardArt.safeRow(g)"):body.index("-- the page under a tapped card")]
        for token in ('"clothColour", "cloth", "familyColour", "trimColour"', "typeof(g[field]) ~= \"Color3\"", "local copy = {}", "copy[field] = nil", "return copy"):
            self.assertIn(token, helper)
        self.assertEqual(body.count("g = CardArt.safeRow(g)"), 2)
        draw = body[body.index("function CardArt.draw(parent, g, opts)"):body.index("-- ---------------------------------------------------------------- the tap page")]
        page = body[body.index("function CardArt.page(parent, g, opts)"):]
        self.assertIn("g = CardArt.safeRow(g)", draw)
        self.assertIn("g = CardArt.safeRow(g)", page)
        self.assertLess(draw.index("g = CardArt.safeRow(g)"), draw.index('root = Instance.new("Frame")'))
        self.assertLess(page.index("g = CardArt.safeRow(g)"), page.index('local page = frame(parent, "Page"'))
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
