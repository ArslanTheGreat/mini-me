"""Pass 2 round 18: 1 px-style top bevel highlight on the tap page title bar matches the card face."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


class CardPass2Round18(unittest.TestCase):
    def test_page_title_highlight(self) -> None:
        body = src()
        page = body.split("function CardArt.page(parent, g, opts)", 1)[1]
        self.assertIn('local pageTitleTop = frame(page, "Page title highlight", UDim2.fromScale(0.06, 0.04), UDim2.fromScale(0.88, 0.005), TITLE_HIGHLIGHT_INK)',
                      page)
        self.assertIn("pageTitleTop.ZIndex = 2", page)
        self.assertLess(page.index("local titleBar = frame(page"), page.index("pageTitleTop.ZIndex = 2"))
        self.assertIn("heading.ZIndex = 5", page)
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
