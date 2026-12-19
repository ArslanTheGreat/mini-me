"""Pass 54 round 17: no spot overlaps the Cutting House bench plinth."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_bench_clear_all(self) -> None:
        for s in spots():
            self.assertFalse(bench_overlap(s), s["id"])
        for s in GROUND:
            self.assertTrue(on_floor(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
