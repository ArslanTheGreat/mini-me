"""Pass 48 round 10: the companion draw gets its fallback from CardArt.byId, the roster key table."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_companion_uses_cardart_by_id(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        comp = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("CardArt.byId = Roster.byId", art)
        self.assertIn("CardArt.all = Roster.all", art)
        self.assertIn("CardArt.liveRow(girl, CardArt.byId[girl.id])", comp)
        self.assertEqual(comp.count("CardArt.liveRow(girl, CardArt.byId[girl.id])"), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
