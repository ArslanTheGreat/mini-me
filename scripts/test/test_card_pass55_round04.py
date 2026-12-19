"""Pass 55 round 04: ground slab small rim around plinth."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import girl_ground_size, girl_plinth_size


class T(unittest.TestCase):
    def test_ground_slab_small_rim_around_plinth(self) -> None:
        src = read(SERVER)
        rim = (girl_ground_size(src)[0] - girl_plinth_size(src)[0]) / 2
        self.assertGreaterEqual(rim, 0.05)
        self.assertLessEqual(rim, 0.25, 'slab rim was 2.7 studs wide')


if __name__ == "__main__":
    unittest.main(verbosity=2)
