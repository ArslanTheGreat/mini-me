"""Pass 51 round 07: a not-met detail title does not print her hidden name."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror


class T(unittest.TestCase):
    def test_not_met_detail_title(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn('CardArt.LOCKED_TITLE = "CARD - NOT MET"', art)
        self.assertIn('\t\tdetailTitle.Text = "CARD - " .. detailName\n\tend\n\tif not girl.met then\n\t\tdetailTitle.Text = CardArt.LOCKED_TITLE\n\tend', client)
        self.assertLess(client.index('detailTitle.Text = "CARD - " .. detailName'), client.index('detailTitle.Text = CardArt.LOCKED_TITLE'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
