"""Pass 55 round 19: truth start is idempotent."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *


class T(unittest.TestCase):
    def test_truth_start_is_idempotent(self) -> None:
        src = read(SERVER)
        s = read(TRUTH)
        self.assertIn('local started = false', s)
        self.assertIn('if started then', s)
        self.assertIn('started = true', s)
        self.assertLess(s.index('if started then'), s.index('report("before", mod)'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
