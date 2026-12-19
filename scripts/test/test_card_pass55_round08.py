"""Pass 55 round 08: ground slabs do not overlap each other."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import girl_ground_size, slabs_overlap


class T(unittest.TestCase):
    def test_ground_slabs_do_not_overlap_each_other(self) -> None:
        src = read(SERVER)
        half = girl_ground_size(src)[0] / 2
        for i, a in enumerate(ABOVE):
            for b in ABOVE[i + 1:]:
                self.assertFalse(slabs_overlap(a, b, half), a['id'] + ' slab overlaps ' + b['id'])


if __name__ == "__main__":
    unittest.main(verbosity=2)
