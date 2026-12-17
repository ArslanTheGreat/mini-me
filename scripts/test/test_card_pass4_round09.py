"""Pass 4 round 9: a quiet dark stroke on the party edge title keeps it legible over bright world areas."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass4Round09(unittest.TestCase):
    def test_edge_title_stroke(self) -> None:
        body = src()
        self.assertIn("edgeTitle.TextStrokeColor3 = Color3.fromRGB(20, 17, 15)", body)
        self.assertIn("edgeTitle.TextStrokeTransparency = 0.5", body)
        self.assertIn("edgeTitle.TextTruncate = Enum.TextTruncate.AtEnd", body)
        self.assertLess(body.index("edgeTitle.TextTruncate = Enum.TextTruncate.AtEnd"), body.index("edgeTitle.Parent = edge"))
        self.assertLess(body.index("edgeTitle.Parent = edge"), body.index("edgeTitle.TextStrokeColor3"))
        self.assertLess(body.index("edgeTitle.TextStrokeColor3"), body.index("edgeRule.Parent = edge"))
        self.assertEqual(body.count("edgeTitle.TextStrokeColor3"), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
