"""Pass 9 round 10: announceCard rejects a NaN or infinite numeric girlId."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass9Round10(unittest.TestCase):
    def test_announce_non_finite_number(self) -> None:
        body = src()
        block = body[body.index("local function announceCard(girlId)"):body.index("local cinemaToken = 0")]
        pinned = (
            'local function announceCard(girlId)\n'
            '\tif type(girlId) ~= "string" and type(girlId) ~= "number" then\n'
            '\t\treturn\n'
            '\tend\n'
            '\tlocal girl = girlById(girlId)'
        )
        self.assertIn(pinned, block)
        clean = (
            '\tif type(girlId) == "number" and (girlId ~= girlId or girlId == math.huge or girlId == -math.huge) then\n'
            '\t\treturn\n'
            '\tend'
        )
        self.assertIn(clean, block)
        self.assertLess(block.index(pinned), block.index(clean))
        self.assertLess(block.index(clean), block.index("pendingGirl = girlId"))
        self.assertEqual(block.count('type(girlId) == "number" and (girlId ~= girlId'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
