"""Pass 55 round 07: all ground slabs clear map solids."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import ground_hits


class T(unittest.TestCase):
    def test_all_ground_slabs_clear_map_solids(self) -> None:
        src = read(SERVER)
        for sp in GROUND:
            self.assertEqual(ground_hits(src, sp), (), sp['id'] + ' find ground overlaps a solid map prop')


if __name__ == "__main__":
    unittest.main(verbosity=2)
