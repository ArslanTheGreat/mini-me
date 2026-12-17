"""Pass 3 round 10: the reveal chip gets a thin neutral stone border that matches the card frame."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass3Round10(unittest.TestCase):
    def test_reveal_chip_border(self) -> None:
        body = src()
        self.assertIn('local chipStroke = Instance.new("UIStroke")', body)
        self.assertIn("chipStroke.Color = Color3.fromRGB(110, 103, 92)", body)
        self.assertIn("chipStroke.Thickness = 1", body)
        self.assertIn("chipStroke.Transparency = 0.25", body)
        self.assertIn("chipStroke.Parent = revealChip", body)
        self.assertLess(body.index("chipCorner.Parent = revealChip"), body.index("chipStroke.Parent = revealChip"))
        self.assertEqual(body.count("chipStroke.Parent = revealChip"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
