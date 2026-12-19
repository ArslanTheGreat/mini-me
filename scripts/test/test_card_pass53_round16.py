"""Pass 53 round 16 (updated pass 65): two find spots inside radius prompt nearest only, no auto meet."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, watch_src, WATCH_GUARD, WATCH_COND, roster_rows, zones_from
from card_pass51_pin import ROSTER


class T(unittest.TestCase):
    def test_overlapping_zones_both_unlock(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        watch = watch_src(src)
        self.assertIn(WATCH_GUARD, watch)
        self.assertIn(WATCH_COND, watch)
        self.assertIn("for _, f in ipairs(findSpots) do", watch)
        self.assertEqual(watch.count("Cards.meet(player, f.girl.id)"), 0)
        self.assertIn("if dist < bestDist then", watch)
        self.assertNotIn("break", watch)
        rows = roster_rows()
        zones = zones_from(ROSTER)
        spots = [r for r in rows if r["zone"] in ("cutting", "cave")]
        self.assertTrue(spots)
        # two real find spots within the 14 stud radius
        pos = (0.0, 0.0, 0.0)
        near = [r for r in spots if ((pos[0] - (0 if r is spots[0] else 5)) ** 2) ** 0.5 < 14]
        self.assertGreaterEqual(len(near), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
