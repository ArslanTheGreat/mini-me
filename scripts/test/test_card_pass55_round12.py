"""Pass 55 round 12: crest floor glow reaches 14 studs."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import math
from card_pass55_pin import *
from card_pass55_pin import girl_light_range, girl_gem_cf, meet_radius


class T(unittest.TestCase):
    def test_crest_floor_glow_reaches_14_studs(self) -> None:
        src = read(SERVER)
        r = girl_light_range(src)
        lift = girl_gem_cf(src)
        m = meet_radius(src)
        floor_r = math.sqrt(max(0.0, r*r - lift*lift))
        self.assertGreaterEqual(floor_r, m - 0.05, 'floor glow stops before the 14-stud unlock radius')


if __name__ == "__main__":
    unittest.main(verbosity=2)
