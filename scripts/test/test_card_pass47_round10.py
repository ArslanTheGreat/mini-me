"""Pass 47 round 10: Floating card draw uses live girl data, fresh level and reveal state in the signature."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_companion_face_live_draw(self):
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("CardArt.draw(holder, CardArt.liveRow(girl, CardArt.byId[girl.id]), { met = girl.met, bond = CardArt.bondFraction(girl.bond), count = girl.level })", src)
        self.assertIn('.. "|" .. tostring(girl.revealed or false)', src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
