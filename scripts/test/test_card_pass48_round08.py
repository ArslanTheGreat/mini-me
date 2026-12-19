"""Pass 48 round 08: the companion fallback stays safe when a girl id has no roster row."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_companion_unknown_id_safe(self) -> None:
        comp = read(COMP)
        mirror(self, COMP, MAP_COMP)
        art = read(ART)
        mirror(self, ART, MAP_ART)
        live = art[art.index("local function liveRow(live, fallback)"):art.index("CardArt.liveRow = liveRow")]
        self.assertIn('type(fallback) == "table"', live)
        self.assertIn("CardArt.liveRow(girl, CardArt.byId[girl.id])", comp)
        self.assertIn("CardArt.byId = Roster.byId", art)


if __name__ == "__main__":
    unittest.main(verbosity=2)
