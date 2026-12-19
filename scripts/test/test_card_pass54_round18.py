"""Pass 54 round 18: BETA and map Roster zone bases stay equal and above-ground bases match the floor."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_roster_mirror_zones(self) -> None:
        a = zone_bases(ROSTER)
        b = zone_bases(MAP_ROSTER)
        for zone in ("street", "plaza", "cutting", "cave", "deep", "tree"):
            self.assertEqual(a[zone], b[zone], zone)
        for zone in ("street", "plaza", "cutting"):
            self.assertAlmostEqual(a[zone][1], 0.0, delta=0.25, msg=zone)
        self.assertEqual(a["cave"], (4000.0, 12.5, 748.0))
        self.assertEqual(a["deep"], (4046.0, -18.0, 770.0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
