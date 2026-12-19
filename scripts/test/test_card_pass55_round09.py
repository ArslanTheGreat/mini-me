"""Pass 55 round 09: cutting ground slabs clear the bench."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import girl_ground_size, bench_gap


class T(unittest.TestCase):
    def test_cutting_ground_slabs_clear_the_bench(self) -> None:
        src = read(SERVER)
        half = girl_ground_size(src)[0] / 2
        for sp in CUTTING:
            self.assertGreaterEqual(bench_gap(sp, half), 1.0, sp['id'] + ' ground slab sits too close to the bench plinth')


if __name__ == "__main__":
    unittest.main(verbosity=2)
