"""Pass 53 round 13: unknown saved met ids are dropped and never enter state or snapshot."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, saved_src, STRICT_SAVED, clean_met, met_list, roster_rows, zones_from
from card_pass51_pin import ROSTER


class T(unittest.TestCase):
    def test_unknown_saved_met_ids_dropped(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        saved = saved_src(src)
        self.assertIn(STRICT_SAVED, saved)
        self.assertIn("for _, g in ipairs(Roster.all) do", saved)
        rows = roster_rows()
        met = clean_met({"mica": True, "ghost": True, "notyet": True, "": True}, rows)
        self.assertEqual(set(met), {r["id"] for r in rows})
        self.assertNotIn("ghost", met)
        self.assertNotIn("notyet", met)
        self.assertEqual(met_list(met, rows), ["mica"])
        self.assertEqual(set(zones_from(ROSTER)), {"street", "plaza", "cutting", "cave", "deep", "tree"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
