"""Pass 55 round 17: truth light matches unlock radius."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import math
from card_pass55_pin import *
from card_pass55_pin import truth_light_range, truth_gem_cf, meet_radius


class T(unittest.TestCase):
    def test_truth_light_matches_unlock_radius(self) -> None:
        src = read(SERVER)
        s = read(TRUTH)
        r = truth_light_range(s)
        lift = truth_gem_cf(s)
        m = meet_radius(read(SERVER))
        self.assertGreaterEqual(r, m)
        self.assertGreaterEqual(math.sqrt(max(0.0, r*r - lift*lift)), m - 0.05)


if __name__ == "__main__":
    unittest.main(verbosity=2)
