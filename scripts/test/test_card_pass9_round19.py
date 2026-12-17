"""Pass 9 round 19: a whitespace-only girl id still gives the reveal chip a visible name."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass9Round19(unittest.TestCase):
    def test_chip_whitespace_id_fallback(self) -> None:
        body = src()
        block = body[body.index("local function announceCard(girlId)"):body.index("local cinemaToken = 0")]
        pass8 = (
            '\tif girl and type(girl.name) == "string" and not string.find(chipName, "%S") then\n'
            '\t\tlocal chipFallback = (type(girlId) == "string" or type(girlId) == "number") and tostring(girlId) or ""\n'
            '\t\trevealChip.Text = "New card: " .. chipFallback .. "  -  tap"\n'
            '\tend'
        )
        clean = (
            '\tif not string.find(chipName, "%S") then\n'
            '\t\tlocal chipId = (type(girlId) == "string" or (type(girlId) == "number" and girlId == girlId and girlId ~= math.huge and girlId ~= -math.huge)) and tostring(girlId) or ""\n'
            '\t\tif not string.find(chipId, "%S") then\n'
            '\t\t\tchipId = "?"\n'
            '\t\tend\n'
            '\t\trevealChip.Text = "New card: " .. chipId .. "  -  tap"\n'
            '\tend'
        )
        self.assertIn(pass8, block)
        self.assertIn(clean, block)
        self.assertLess(block.index(pass8), block.index(clean))
        self.assertLess(block.index(clean), block.index("local chipViewW ="))
        self.assertEqual(block.count("local chipId ="), 1)
        self.assertEqual(block.count("local chipFallback ="), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
