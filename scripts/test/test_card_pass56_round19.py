"""Pass 56 round 19: findtruth label lift named and matches girlcards."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import re
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_findtruth_label_lift_named_and_matches_girlcards(self) -> None:
        t = read(TRUTH)
        s = read(SERVER)
        self.assertIn("local FIND_LABEL_LIFT = 3.4", t)
        self.assertIn("billboard.StudsOffset = Vector3.new(0, FIND_LABEL_LIFT, 0)", t)
        girl = re.search(r"local FIND_LABEL_LIFT = ([0-9.]+)", s)
        truth = re.search(r"local FIND_LABEL_LIFT = ([0-9.]+)", t)
        self.assertAlmostEqual(float(girl.group(1)), float(truth.group(1)), places=3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
