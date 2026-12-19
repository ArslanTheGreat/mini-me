"""Pass 55 round 02: ground slab does not sink the plinth."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import girl_ground_cf, girl_ground_size, girl_plinth_cf, girl_plinth_size


class T(unittest.TestCase):
    def test_ground_slab_does_not_sink_the_plinth(self) -> None:
        src = read(SERVER)
        gcf = girl_ground_cf(src)
        gs = girl_ground_size(src)
        pcf = girl_plinth_cf(src)
        ps = girl_plinth_size(src)
        self.assertLessEqual(gcf + gs[1] / 2, pcf - ps[1] / 2 + 0.0001, 'ground top must not overlap the plinth base')


if __name__ == "__main__":
    unittest.main(verbosity=2)
