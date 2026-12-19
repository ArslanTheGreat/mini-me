"""Pass 8 round 12: PartyFn replies replace state only when they are tables."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass8Round12(unittest.TestCase):
    def test_party_reply_table_guard(self) -> None:
        body = src()
        self.assertEqual(body.count("state = PartyFn:InvokeServer(list) or state"), 3)
        self.assertEqual(body.count("local previousState = state"), 3)
        self.assertEqual(body.count("if type(state) ~= \"table\" then"), 3)
        for tabs in ("\t\t\t\t", "\t\t\t\t\t\t", "\t\t\t"):
            clean = (
                tabs + 'local previousState = state\n'
                + tabs + 'local partyOk = pcall(function()\n'
                + tabs + '\tstate = PartyFn:InvokeServer(list) or state\n'
                + tabs + 'end)\n'
                + tabs + 'if not partyOk then\n'
                + tabs + '\tstate = previousState\n'
                + tabs + 'end\n'
                + tabs + 'if type(state) ~= "table" then\n'
                + tabs + '\tstate = previousState\n'
                + tabs + 'end'
            )
            self.assertIn(clean, body)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
