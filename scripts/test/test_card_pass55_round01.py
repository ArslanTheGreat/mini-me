"""Pass 55 round 01: ground slab top flush."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import girl_ground_cf, girl_ground_size


class T(unittest.TestCase):
    def test_ground_slab_top_flush(self) -> None:
        src = read(SERVER)
        ground_cf = girl_ground_cf(src)
        size = girl_ground_size(src)
        top = ground_cf + size[1] / 2
        self.assertAlmostEqual(top, 0.0, places=3, msg='Find ground top must sit flush with the new floor base, not 0.1 above it')


if __name__ == "__main__":
    unittest.main(verbosity=2)
