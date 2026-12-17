"""Pass 10 round 10: the reveal cinema heading cannot stay empty for whitespace ids."""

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


class CardPass10Round10(unittest.TestCase):
    def test_cinema_name_final_fallback(self) -> None:
        body = src(CLIENT)
        clean = (
            '\tif cinemaName.Text == "" then\n'
            '\t\tcinemaName.Text = "?"\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('\t\tcinemaName.Text = string.upper(revealFallback)\n\tend'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local camName = workspace.CurrentCamera'))
        self.assertEqual(body.count('cinemaName.Text = "?"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
