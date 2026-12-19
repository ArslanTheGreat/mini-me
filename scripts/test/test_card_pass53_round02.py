"""Pass 53 round 02: only built find spots on the six real map zones trigger a meet."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, ROSTER, MAP_ROSTER, read, mirror, zones_from, roster_rows, build_src, watch_src, WATCH_GUARD, WATCH_COND


class T(unittest.TestCase):
    def test_zone_guard_and_six_real_zones(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        zones, mz = zones_from(ROSTER), zones_from(MAP_ROSTER)
        names = {"street": "Wellmouth street", "plaza": "Wellmouth plaza", "cutting": "Cutting House bench",
                 "cave": "mine mouth", "deep": "bottom of the mine", "tree": "Great Tree route"}
        self.assertEqual(zones, names)
        for key, name in zones.items():
            self.assertEqual(mz[key], name)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        for r in rows:
            self.assertIn(r["zone"], zones, r["id"])
        self.assertIn("Roster.placed()", build_src(src))
        watch = watch_src(src)
        self.assertIn(WATCH_GUARD, watch)
        self.assertIn(WATCH_COND, watch)


if __name__ == "__main__":
    unittest.main(verbosity=2)
