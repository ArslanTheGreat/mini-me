"""Pass 7 round 8: card client girlById tolerates a bad girls list and non-table rows."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass7Round08(unittest.TestCase):
    def test_client_girl_lookup(self) -> None:
        body = src()
        clean = (
            'local function girlById(id)\n'
            '\tlocal list = type(state.girls) == "table" and state.girls or {}\n'
            '\tfor _, g in ipairs(list) do\n'
            '\t\tif type(g) == "table" and g.id == id then\n'
            '\t\t\treturn g\n'
            '\t\tend\n'
            '\tend\n'
            '\treturn nil\n'
            'end'
        )
        self.assertIn(clean, body)
        block = body[body.index("local function girlById(id)"):body.index("\n\n-- ---------------------------------------------------------------- the party edge")]
        self.assertNotIn("ipairs(state.girls)", block)
        self.assertEqual(block.count("type(state.girls) == \"table\""), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
