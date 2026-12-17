"""Pass 7 round 6: companion party list and change key tolerate a bad party value."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass7Round06(unittest.TestCase):
    def test_party_list_and_key(self) -> None:
        body = src()
        helper = (
            'local function partyList()\n'
            '\treturn type(state.party) == "table" and state.party or {}\n'
            'end\n\n'
            'local function partyKey()\n'
            '\tlocal parts = {}\n'
            '\tfor _, id in ipairs(partyList()) do\n'
            '\t\ttable.insert(parts, tostring(id))\n'
            '\tend\n'
            '\treturn table.concat(parts, ",")\n'
            'end'
        )
        self.assertIn(helper, body)
        self.assertIn("\tlastParty = partyKey()\n\tfor i, id in ipairs(partyList()) do", body)
        self.assertIn("\tlocal key = partyKey()", body)
        self.assertNotIn("table.concat(state.party or {}, ",")", body)
        self.assertNotIn("ipairs(state.party)", body)
        self.assertEqual(body.count("local function partyList()"), 1)
        self.assertEqual(body.count("local function partyKey()"), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
