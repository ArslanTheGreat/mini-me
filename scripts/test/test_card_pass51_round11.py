"""Pass 51 round 11: when a whole tier is met its veil stays off and its loyals stay visible."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, draw_src, page_src, roster_rows


class T(unittest.TestCase):
    def test_whole_tier_met(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        draw = draw_src(art)
        page = page_src(art)
        self.assertEqual(draw.count('if not met then\n\t\tlocal veil'), 1)
        self.assertIn('if not met then\n\t\tlocal coverVeil', draw)
        self.assertNotIn("met = girl.met or true", client)
        self.assertIn("CardArt.draw(inner, CardArt.byId[girl.id] or girl, { met = girl.met, bond = CardArt.bondFraction(girl.bond) })", client)
        self.assertIn("if not met then\n\t\theading.Text = \"NOT MET\"", page)
        rows = roster_rows()
        prism = [r for r in rows if r["rarity"] == "Prism"]
        self.assertEqual(len(prism), 2)
        self.assertTrue(all(r["met"] if "met" in r else True for r in prism))


if __name__ == "__main__":
    unittest.main(verbosity=2)
