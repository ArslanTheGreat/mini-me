"""Pass 48 round 07: the companion live row fills missing roster fields for all 43 girls."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, roster_rows


class T(unittest.TestCase):
    def test_companion_live_merge_fields(self) -> None:
        comp = read(COMP)
        mirror(self, COMP, MAP_COMP)
        art = read(ART)
        mirror(self, ART, MAP_ART)
        server = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn("CardArt.liveRow(girl, CardArt.byId[girl.id])", comp)
        live = art[art.index("local function liveRow(live, fallback)"):art.index("CardArt.liveRow = liveRow")]
        for field in ("crest", "style", "familyColour", "clothColour", "trimColour", "skinColour", "hairColour", "eyeColour"):
            self.assertIn(field, live)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        for row in rows:
            self.assertIn('id = g.id,', server)
            self.assertIn('name = g.name,', server)
            self.assertIn('family = g.family,', server)
            self.assertIn('rarity = g.rarity,', server)
            self.assertIn('role = g.role,', server)
            self.assertIn('ability = g.ability,', server)


if __name__ == "__main__":
    unittest.main(verbosity=2)
