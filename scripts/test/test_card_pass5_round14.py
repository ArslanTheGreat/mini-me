"""Pass 5 round 14: the reveal chip label uses a string-only cleaned name, never a table address."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass5Round14(unittest.TestCase):
    def test_chip_text_safe_clean(self) -> None:
        body = src()
        block = body[body.index("local function announceCard(girlId)"):body.index("local cinemaToken = 0")]
        clean = (
            '\tlocal chipName = girl and type(girl.name) == "string" and girl.name or ""\n'
            '\tchipName = string.gsub(chipName, "%c+", " ")\n'
            '\tif chipName == "" then\n'
            '\t\tchipName = tostring(girlId)\n'
            '\tend\n'
            '\trevealChip.Text = "New card: " .. chipName .. "  -  tap"'
        )
        self.assertIn(clean, block)
        self.assertNotIn("((girl and girl.name) or tostring(girlId))", body)
        self.assertLess(block.index("local chipName ="), block.index("revealChip.Text ="))
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
