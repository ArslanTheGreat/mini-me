"""Pass 53 round 18: both girls in a two-girl unlock drop their veils and open detail unlocked."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, watch_src, DUP_GUARD, WATCH_GUARD, WATCH_COND
from card_pass51_pin import CLIENT, MAP_CLIENT, mirror as client_mirror, between


class T(unittest.TestCase):
    def test_two_girls_both_clear_locked_placeholders(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn(DUP_GUARD, src)
        self.assertIn(WATCH_GUARD, watch_src(src))
        self.assertIn(WATCH_COND, watch_src(src))
        client = read(CLIENT)
        client_mirror(self, CLIENT, MAP_CLIENT)
        refresh = between(client, "function refreshAllNow()", "-- Pass 90: the CARDS button is gone")
        self.assertIn("openDetail(detailGirlId)", refresh)
        self.assertIn("drawEdge", refresh)
        self.assertIn("drawPageNow", refresh)
        for token in (
            "CardArt.draw(inner, CardArt.byId[girl.id] or girl, { met = girl.met, bond = CardArt.bondFraction(girl.bond) })",
            "CardArt.draw(detailCard, row, { met = girl.met, bond = bondValue, count = girl.level })",
            "CardArt.page(detailPage, row, { met = girl.met, bond = bondValue, count = girl.level })",
        ):
            self.assertIn(token, client)


if __name__ == "__main__":
    unittest.main(verbosity=2)
