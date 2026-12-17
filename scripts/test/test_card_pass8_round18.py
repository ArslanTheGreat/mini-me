"""Pass 8 round 18: a whitespace-only girl name falls back to the id in the reveal chip."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass8Round18(unittest.TestCase):
    def test_chip_whitespace_name_fallback(self) -> None:
        body = src()
        block = body[body.index("local function announceCard(girlId)"):body.index("local cinemaToken = 0")]
        clean = (
            '\tif girl and type(girl.name) == "string" and not string.find(chipName, "%S") then\n'
            '\t\tlocal chipFallback = (type(girlId) == "string" or type(girlId) == "number") and tostring(girlId) or ""\n'
            '\t\trevealChip.Text = "New card: " .. chipFallback .. "  -  tap"\n'
            '\tend'
        )
        self.assertIn(clean, block)
        self.assertLess(block.index('revealChip.Text = "New card: " .. chipName .. "  -  tap"'), block.index(clean))
        self.assertLess(block.index(clean), block.index("local chipViewW ="))
        self.assertEqual(block.count("local chipFallback ="), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
