"""Pass 54 round 06: cutting spots clear the Cutting House bench and plinth."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_cutting_clear_of_bench(self) -> None:
        cutting = [s for s in spots() if s["zone"] == "cutting"]
        self.assertEqual(len(cutting), 5)
        for s in cutting:
            self.assertFalse(bench_overlap(s), s["id"] + " overlaps the CuttingHouse plinth/bench/Find plinth")
            self.assertTrue(on_floor(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
