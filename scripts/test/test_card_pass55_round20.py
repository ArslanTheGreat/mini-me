"""Pass 55 round 20: findground offsets flush and copies kept."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import fg_step_cf, fg_lip_cf


class T(unittest.TestCase):
    def test_findground_offsets_flush_and_copies_kept(self) -> None:
        src = read(SERVER)
        g = read(GROUND_SRC)
        base_lift = girl_plinth_cf(src)
        step_top = fg_step_cf(g) + 1.4 / 2 + base_lift
        lip_top = fg_lip_cf(g) + 1.0 / 2 + base_lift
        self.assertAlmostEqual(step_top, 0.0, places=3, msg='Find step top')
        self.assertAlmostEqual(lip_top, 0.0, places=3, msg='Find lip top')
        mirror(self, SERVER, MAP_SERVER)
        mirror(self, TRUTH, MAP_TRUTH)
        mirror(self, GROUND_SRC, MAP_GROUND_SRC)


if __name__ == "__main__":
    unittest.main(verbosity=2)
