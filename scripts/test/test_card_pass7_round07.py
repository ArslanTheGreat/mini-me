"""Pass 7 round 7: companion girlById tolerates a bad girls list and non-table rows."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass7Round07(unittest.TestCase):
    def test_companion_girl_lookup(self) -> None:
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
        self.assertNotIn("for _, g in ipairs(state.girls) do", body)
        self.assertEqual(body.count("type(state.girls) == \"table\""), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
