"""Pass 7 round 10: the collection grid builds a clean girls list and skips bad rows."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass7Round10(unittest.TestCase):
    def test_draw_page_girls_guard(self) -> None:
        body = src()
        page = body.split("function drawPageNow()", 1)[1].split("-- ---------------------------------------------------------------- the reveal cinematic", 1)[0]
        clean = (
            '\tlocal list = type(state.girls) == "table" and state.girls or {}\n'
            '\tlocal girls = {}\n'
            '\tfor _, g in ipairs(list) do\n'
            '\t\tif type(g) == "table" then\n'
            '\t\t\ttable.insert(girls, g)\n'
            '\t\tend\n'
            '\tend'
        )
        self.assertIn(clean, page)
        self.assertLess(page.index(clean), page.index("local byId = {}"))
        self.assertEqual(page.count("for _, g in ipairs(girls) do"), 4)
        self.assertNotIn("ipairs(state.girls)", page)
        self.assertEqual(page.count('type(state.girls) == "table"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
