"""Pass 8 round 13: client boot log tolerates a bad girls list or party table."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass8Round13(unittest.TestCase):
    def test_boot_log_guards(self) -> None:
        body = src()
        clean = (
            '\tlocal girlCount = type(state.girls) == "table" and #state.girls or 0\n'
            '\tlocal partyParts = {}\n'
            '\tif type(state.party) == "table" then\n'
            '\t\tfor _, id in ipairs(state.party) do\n'
            '\t\t\tif type(id) == "string" or type(id) == "number" then\n'
            '\t\t\t\ttable.insert(partyParts, tostring(id))\n'
            '\t\t\tend\n'
            '\t\tend\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index(clean), body.index('print(string.format("[Cards] client ready:'))
        self.assertNotIn('#state.girls, table.concat(state.party, ",")', body)
        self.assertEqual(body.count("local partyParts = {}"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
