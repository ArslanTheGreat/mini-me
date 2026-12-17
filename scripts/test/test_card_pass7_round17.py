"""Pass 7 round 17: announceCard rejects a girlId that is not a string or number."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass7Round17(unittest.TestCase):
    def test_announce_id_guard(self) -> None:
        body = src()
        clean = (
            'local function announceCard(girlId)\n'
            '\tif type(girlId) ~= "string" and type(girlId) ~= "number" then\n'
            '\t\treturn\n'
            '\tend\n'
            '\tlocal girl = girlById(girlId)'
        )
        self.assertIn(clean, body)
        block = body[body.index("local function announceCard(girlId)"):body.index("local cinemaToken = 0")]
        self.assertLess(block.index('type(girlId) ~= "string"'), block.index("pendingGirl = girlId"))
        self.assertIn("revealChip.Visible = not cinema.Visible", block)
        self.assertEqual(body.count('type(girlId) ~= "string" and type(girlId) ~= "number"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
