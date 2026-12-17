"""Pass 3 round 19: a long party edge title truncates at the end instead of spilling over the rule."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass3Round19(unittest.TestCase):
    def test_edge_title_truncate(self) -> None:
        body = src()
        self.assertIn('edgeTitle.Text = HudLayout.displayName("PARTY")\nedgeTitle.TextTruncate = Enum.TextTruncate.AtEnd\nedgeTitle.Parent = edge', body)
        self.assertLess(body.index("edgeTitle.TextTruncate = Enum.TextTruncate.AtEnd"), body.index("edgeTitle.Parent = edge"))
        self.assertLess(body.index("edgeTitle.Parent = edge"), body.index("edgeRule.Parent = edge"))
        self.assertEqual(body.count("edgeTitle.TextTruncate"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
