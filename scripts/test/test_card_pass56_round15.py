"""Pass 56 round 15: findground step and lips match 2.8 slab."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_findground_step_and_lips_match_2_8_slab(self) -> None:
        g = read(GROUND)
        cs = consts(g)
        self.assertAlmostEqual(cs.get("FIND_GROUND_SIZE", -1), 2.8, places=2)
        step = re.search(r"step\.Size = Vector3\.new\(([^,]+),\s*([^,]+),\s*([^)]+)\)", g)
        self.assertAlmostEqual(expr_value(g, step.group(1)), 2.8, places=2)
        self.assertAlmostEqual(expr_value(g, step.group(3)), 2.8, places=2)
        lip = re.search(r"lip\.Size = Vector3\.new\(([^,]+),\s*([^,]+),\s*([^)]+)\)", g)
        self.assertAlmostEqual(expr_value(g, lip.group(3)), 2.6, places=2)
        cf = re.search(r"lip\.CFrame = CFrame\.new\(p\.X \+ sx \* ([^,]+),", g)
        self.assertAlmostEqual(expr_value(g, cf.group(1)), 1.85, places=2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
