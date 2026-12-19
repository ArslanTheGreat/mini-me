"""Pass 51 round 16: meeting a girl while her detail is open refreshes the title and unlocks the page."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, between, page_src


class T(unittest.TestCase):
    def test_live_meet_open_detail(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        refresh = between(client, "function refreshAllNow()", "-- Pass 90: the CARDS button is gone")
        self.assertIn("openDetail(detailGirlId)", refresh)
        open_detail = between(client, "openDetail = function(target)", "function drawPageNow()")
        self.assertIn("CardArt.draw(detailCard, row, { met = girl.met, bond = bondValue, count = girl.level })", open_detail)
        self.assertIn("CardArt.page(detailPage, row, { met = girl.met, bond = bondValue, count = girl.level })", open_detail)
        self.assertIn('if not girl.met then\n\t\tdetailTitle.Text = CardArt.LOCKED_TITLE\n\tend', open_detail)
        page = page_src(art)
        self.assertIn("local met = opts.met ~= false", page)
        self.assertIn("if not met then\n\t\theading.Text = \"NOT MET\"", page)


if __name__ == "__main__":
    unittest.main(verbosity=2)
