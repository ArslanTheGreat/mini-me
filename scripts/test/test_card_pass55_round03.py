"""Pass 55 round 03: ground slab trimmed to 2 8."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import girl_ground_size


class T(unittest.TestCase):
    def test_ground_slab_trimmed_to_2_8(self) -> None:
        src = read(SERVER)
        size = girl_ground_size(src)
        self.assertAlmostEqual(size[0], 2.8, places=2)
        self.assertAlmostEqual(size[2], 2.8, places=2)
        self.assertLessEqual(size[0], 3.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
