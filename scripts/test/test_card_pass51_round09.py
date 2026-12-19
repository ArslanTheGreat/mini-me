"""Pass 51 round 09: with 1 met girl only her veil drops and she keeps a normal detail."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, draw_src, page_src, grid_src


class T(unittest.TestCase):
    def test_one_met_veil_and_detail(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        draw = draw_src(art)
        page = page_src(art)
        self.assertIn('if not met then\n\t\tlocal veil = frame(root, "Not met"', draw)
        self.assertIn('if not met then\n\t\tlocal coverVeil = frame(cover, "Redesign veil"', draw)
        self.assertIn("if not met then\n\t\theading.Text = \"NOT MET\"", page)
        self.assertIn('if not girl.met then\n\t\tdetailTitle.Text = CardArt.LOCKED_TITLE\n\tend', client)
        self.assertIn("CardArt.draw(inner, CardArt.byId[girl.id] or girl, { met = girl.met, bond = CardArt.bondFraction(girl.bond) })", grid_src(client))


if __name__ == "__main__":
    unittest.main(verbosity=2)
