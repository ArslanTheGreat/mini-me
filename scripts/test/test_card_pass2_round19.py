"""Pass 2 round 19: 1 px FRAME_RIM border on the tap page stat strip matches the description box."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


class CardPass2Round19(unittest.TestCase):
    def test_page_stat_strip_edge(self) -> None:
        body = src()
        page = body.split("function CardArt.page(parent, g, opts)", 1)[1]
        self.assertIn('local statStrip = frame(page, "Page stat strip", UDim2.fromScale(0.06, 0.76), UDim2.fromScale(0.88, 0.09), RARITY_BAR_INK)',
                      page)
        self.assertIn("statStrip.ZIndex = 1", page)
        self.assertIn('statEdge.Name = "Page stat strip edge"', page)
        self.assertIn("statEdge.Color = FRAME_RIM", page)
        self.assertIn("statEdge.Thickness = 1", page)
        self.assertIn("statEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border", page)
        self.assertIn("statEdge.Parent = statStrip", page)
        self.assertLess(page.index("statStrip.ZIndex = 1"), page.index("statEdge.Parent = statStrip"))
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
