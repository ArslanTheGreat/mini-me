"""Pass 55 round 11: crest light matches meet radius."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import girl_light_range, meet_radius


class T(unittest.TestCase):
    def test_crest_light_matches_meet_radius(self) -> None:
        src = read(SERVER)
        r = girl_light_range(src)
        m = meet_radius(src)
        self.assertGreaterEqual(r, m, 'glow range is smaller than the unlock radius')
        self.assertLessEqual(r, m + 0.5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
