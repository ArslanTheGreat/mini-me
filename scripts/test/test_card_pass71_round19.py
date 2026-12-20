"""Pass 71 full model: lane spacing, stair clamp, settle and plinth avoid plus B roundtrip."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_full_model(self) -> None:
        report_text(self)
        lane = model_party_spacing([(2.0, -1.7, 5.8), (2.0, -1.7, 5.8), (2.0, -1.7, 5.8)])
        self.assertGreaterEqual(lane[1][2] - lane[0][2], 4.2 - 1e-4)
        self.assertGreaterEqual(lane[2][2] - lane[1][2], 4.2 - 1e-4)
        y = model_stair_clamp(9.0, 1.0)
        self.assertLessEqual(y, 1.0 + 2.6 + 0.35 + 2.4)
        still, settled = model_still(0.0, 0.25, 0.0)
        still, settled = model_still(0.0, 0.25, still)
        still, settled = model_still(0.0, 0.25, still)
        still, settled = model_still(0.0, 0.25, still)
        still, settled = model_still(0.0, 0.25, still)
        self.assertTrue(settled)
        out = model_npc_avoid((0, 0, 0), (4.0, -1.7, 0.0), [(4.0, 0.0, 0.0)])
        self.assertGreaterEqual(math.sqrt((out[0] - 4.0) ** 2 + out[2] ** 2), 4.5 - 1e-6)
        off, on, slots_off, slots_on = model_b_roundtrip([True, True, True], [1, 2, 3])
        self.assertEqual((off, on, slots_off, slots_on), ([False] * 3, [True] * 3, [1, 2, 3], [1, 2, 3]))

if __name__ == "__main__":
    unittest.main(verbosity=2)
