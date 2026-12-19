"""Pass 53 round 05: first unlock clears the veil and detail placeholders with the live met state."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import CLIENT, MAP_CLIENT, read, mirror, between
from card_pass53_pin import SERVER, MAP_SERVER, DUP_GUARD


class T(unittest.TestCase):
    def test_unlock_clears_face_detail_and_count(self) -> None:
        server = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn(DUP_GUARD, server)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        refresh = between(client, "function refreshAllNow()", "-- Pass 90: the CARDS button is gone")
        self.assertIn("state = fresh", refresh)
        self.assertIn("drawPageNow", refresh)
        self.assertIn("openDetail(detailGirlId)", refresh)
        self.assertIn("CardArt.draw(inner, CardArt.byId[girl.id] or girl, { met = girl.met, bond = CardArt.bondFraction(girl.bond) })", client)
        self.assertIn("CardArt.draw(detailCard, row, { met = girl.met, bond = bondValue, count = girl.level })", client)
        self.assertIn("CardArt.page(detailPage, row, { met = girl.met, bond = bondValue, count = girl.level })", client)
        self.assertIn('if not girl.met then\n\t\tdetailTitle.Text = CardArt.LOCKED_TITLE\n\tend', client)


if __name__ == "__main__":
    unittest.main(verbosity=2)
