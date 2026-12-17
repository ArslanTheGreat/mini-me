"""Pass 3 round 6: a 1 px neutral rule under the party edge title ties the edge stack to the card frame."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass3Round06(unittest.TestCase):
    def test_edge_title_rule(self) -> None:
        body = src()
        self.assertIn('local edgeRule = Instance.new("Frame")', body)
        self.assertIn('edgeRule.Name = "Title rule"', body)
        self.assertIn("edgeRule.Position = UDim2.new(0, 0, 0, 16)", body)
        self.assertIn("edgeRule.Size = UDim2.new(1, 0, 0, 1)", body)
        self.assertIn("edgeRule.BackgroundColor3 = Color3.fromRGB(110, 103, 92)", body)
        self.assertIn("edgeRule.BackgroundTransparency = 0.35", body)
        self.assertIn("edgeRule.BorderSizePixel = 0", body)
        self.assertIn("edgeRule.ZIndex = 1", body)
        self.assertIn("edgeRule.Parent = edge", body)
        self.assertLess(body.index("edgeTitle.Parent = edge"), body.index("edgeRule.Parent = edge"))
        self.assertLess(body.index("edgeRule.Parent = edge"), body.index("local edgeCards = {}"))
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
