"""Pass 55 round 10: cutting all five unlock from bench approach."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import girl_ground_size, bench_gap, ground_hits


class T(unittest.TestCase):
    def test_cutting_all_five_unlock_from_bench_approach(self) -> None:
        src = read(SERVER)
        half = girl_ground_size(src)[0] / 2
        root = (4148.0, 3.0, 760.0)
        for sp in CUTTING:
            d = ((root[0]-sp['x'])**2 + (root[1]-sp['y'])**2 + (root[2]-sp['z'])**2) ** 0.5
            self.assertLess(d, 14.0, sp['id'] + ' is outside the 14-stud meet radius from the approach')
            self.assertGreaterEqual(bench_gap(sp, half), 1.0, sp['id'] + ' slab is not clear of the bench')
            self.assertEqual(ground_hits(src, sp), (), sp['id'] + ' slab overlaps a map prop')


if __name__ == "__main__":
    unittest.main(verbosity=2)
