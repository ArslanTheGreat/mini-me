"""Pass 56 round 14: findground dead in band removed."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_findground_dead_in_band_removed(self) -> None:
        g = read(GROUND)
        self.assertNotIn("local IN =", g)
        self.assertNotIn("_ = IN", g)


if __name__ == "__main__":
    unittest.main(verbosity=2)
