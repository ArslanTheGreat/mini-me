"""Pass 7 round 11: the R rotate key requires a party table."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass7Round11(unittest.TestCase):
    def test_rotate_party_guard(self) -> None:
        body = src()
        clean = '\telseif input.KeyCode == Enum.KeyCode.R then\n\t\tif type(state.party) == "table" and #state.party > 1 then'
        self.assertIn(clean, body)
        self.assertIn("state = PartyFn:InvokeServer(list) or state", body)
        self.assertEqual(body.count('type(state.party) == "table" and #state.party > 1'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
