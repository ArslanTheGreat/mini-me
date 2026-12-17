"""Pass 6 round 9: collection tier headers end-truncate instead of clipping hard."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass6Round09(unittest.TestCase):
    def test_tier_header_truncate(self) -> None:
        body = src()
        pinned = '\t\t\thead.Text = string.format("%s   %d / %d", string.upper(tier), owned, ofTier)'
        clean = pinned + "\n\t\t\thead.TextTruncate = Enum.TextTruncate.AtEnd\n\t\t\thead.Parent = block"
        self.assertIn(clean, body)
        self.assertLess(body.index(clean), body.index('\t\t\tlocal headRule = Instance.new("Frame")'))
        self.assertEqual(body.count("head.TextTruncate = Enum.TextTruncate.AtEnd"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
