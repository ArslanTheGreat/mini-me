"""Pass 55 round 15: truth step top flush."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import truth_step_size, truth_step_cf


class T(unittest.TestCase):
    def test_truth_step_top_flush(self) -> None:
        src = read(SERVER)
        s = read(TRUTH)
        size = truth_step_size(s)
        top = truth_step_cf(s) + size[1] / 2
        self.assertAlmostEqual(top, 0.0, places=3, msg='FindTruth step top sits 0.2 above the new base')


if __name__ == "__main__":
    unittest.main(verbosity=2)
