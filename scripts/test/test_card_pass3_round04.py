"""Pass 3 round 4: a 1 px neutral rule under each rarity tier header separates header from cards."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass3Round04(unittest.TestCase):
    def test_tier_header_rule(self) -> None:
        body = src()
        self.assertIn('local headRule = Instance.new("Frame")', body)
        self.assertIn('headRule.Name = "Header rule"', body)
        self.assertIn("headRule.Position = UDim2.new(0, 0, 0, 20)", body)
        self.assertIn("headRule.Size = UDim2.new(1, 0, 0, 1)", body)
        self.assertIn("headRule.BackgroundColor3 = Color3.fromRGB(70, 62, 58)", body)
        self.assertIn("headRule.BackgroundTransparency = 0.25", body)
        self.assertIn("headRule.BorderSizePixel = 0", body)
        self.assertIn("headRule.Parent = block", body)
        self.assertLess(body.index("head.Parent = block"), body.index("headRule.Parent = block"))
        self.assertLess(body.index("headRule.Parent = block"), body.index("gridFrame.Position = UDim2.new(0, 0, 0, 26)"))
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
