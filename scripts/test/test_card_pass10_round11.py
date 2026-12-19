"""Pass 10 round 11: the public cards page toggle accepts only boolean open or close values."""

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


class CardPass10Round11(unittest.TestCase):
    def test_toggle_page_boolean_guard(self) -> None:
        body = src(CLIENT)
        # 0b30f7d8 round 16: togglePage now routes through openPage/closePage with the same boolean guard.
        clean = (
            'local function togglePage(on)\n'
            '\tlocal show = if type(on) == "boolean" then on else not page.Visible\n'
            '\tif show then\n'
            '\t\tif page.Visible then\n'
            '\t\t\tlayoutFilters()\n'
            '\t\t\tdrawPageNow()'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("-- Pass 90: the CARDS button is gone. C still opens the page, and the bag has a CARDS slot that calls this."), body.index(clean))
        self.assertLess(body.index(clean), body.index('\t\telse\n\t\t\topenPage()'))
        self.assertEqual(body.count('type(on) == "boolean"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
