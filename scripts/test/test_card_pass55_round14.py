"""Pass 55 round 14: plinth offset named and on floor."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import girl_plinth_cf, girl_plinth_size


class T(unittest.TestCase):
    def test_plinth_offset_named_and_on_floor(self) -> None:
        src = read(SERVER)
        self.assertIn('local FIND_PLINTH_LIFT = 0.2', src)
        self.assertIn('local FIND_PLINTH_HEIGHT = 0.4', src)
        self.assertAlmostEqual(girl_plinth_cf(src), 0.2, places=3)
        self.assertAlmostEqual(girl_plinth_size(src)[1], 0.4, places=3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
