"""Pass 54 round 10: all cutting spots have walkable ground within 14 studs."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_cutting_walkable(self) -> None:
        cutting = [s for s in spots() if s["zone"] == "cutting"]
        self.assertEqual(len(cutting), 5)
        for s in cutting:
            self.assertTrue(on_floor(s), s["id"])
            self.assertTrue(walkable(s), s["id"])
            self.assertFalse(bench_overlap(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
