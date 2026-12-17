"""Pass 7 round 4: Changed and Reveal state events accept only table payloads."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass7Round04(unittest.TestCase):
    def test_state_event_guard(self) -> None:
        body = src()
        changed = (
            'ChangedEv.OnClientEvent:Connect(function(fresh)\n'
            '\tif type(fresh) == "table" then\n'
            '\t\tstate = fresh\n'
            '\tend\n'
            '\trefreshAllNow()\n'
            'end)'
        )
        reveal = (
            'RevealEv.OnClientEvent:Connect(function(fresh, girlId)\n'
            '\tif type(fresh) == "table" then\n'
            '\t\tstate = fresh\n'
            '\tend\n'
            '\trefreshAllNow()\n'
            '\tannounceCard(girlId)\n'
            'end)'
        )
        self.assertIn(changed, body)
        self.assertIn(reveal, body)
        self.assertNotIn("if fresh then", body)
        self.assertEqual(changed.count('if type(fresh) == "table" then'), 1)
        self.assertEqual(reveal.count('if type(fresh) == "table" then'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
