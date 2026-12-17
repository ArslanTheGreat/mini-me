"""Pass 10 round 19: a whitespace-only EdgeMenu attribute does not hide the cards."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass10Round19(unittest.TestCase):
    def test_edge_menu_visible_guard(self) -> None:
        body = src(COMP)
        clean = (
            '\tif type(edge) == "string" and string.find(edge, "%S") then\n'
            '\t\treturn true\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('local edge = pg:GetAttribute("EdgeMenu")'), body.index(clean))
        self.assertLess(body.index(clean), body.index('if pg:GetAttribute("HG_RevealCardOpen") == true then'))
        self.assertEqual(body.count('string.find(edge, "%S")'), 1)
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
