"""Pass 2 round 13: 1 px rank-colour border on the tap page ability pill."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


class CardPass2Round13(unittest.TestCase):
    def test_page_pill_edge(self) -> None:
        body = src()
        page = body.split("function CardArt.page(parent, g, opts)", 1)[1]
        self.assertIn("pillCorner.CornerRadius = UDim.new(0.5, 0)", page)
        self.assertIn('local pillEdge = Instance.new("UIStroke")', page)
        self.assertIn('pillEdge.Name = "Ability pill edge"', page)
        self.assertIn("pillEdge.Color = rank.colour", page)
        self.assertIn("pillEdge.Thickness = 1", page)
        self.assertIn("pillEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border", page)
        self.assertIn("pillEdge.Parent = pill", page)
        self.assertLess(page.index("pillCorner.Parent = pill"), page.index("pillEdge.Parent = pill"))
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
