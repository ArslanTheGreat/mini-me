"""Pass 56 round 16: findground y offsets flush base under plinth center."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_findground_y_offsets_flush_base_under_plinth_center(self) -> None:
        g = read(GROUND)
        s = read(SERVER)
        cs = consts(g)
        girl_lift = consts(s).get("FIND_PLINTH_LIFT")
        self.assertIsNotNone(girl_lift, "GirlCards FIND_PLINTH_LIFT is missing")
        lift = cs.get("FIND_PLINTH_LIFT")
        self.assertIsNotNone(lift, "FindGround FIND_PLINTH_LIFT is missing")
        self.assertAlmostEqual(lift, girl_lift, places=3)
        step = re.search(r"step\.CFrame = CFrame\.new\(p\.X,\s*p\.Y\s*([+-])\s*([^,]+),\s*p\.Z\)", g)
        self.assertIsNotNone(step)
        step_off = expr_value(g, step.group(1) + "(" + step.group(2) + ")")
        step_h = cs.get("FIND_GROUND_HEIGHT", 1.4)
        self.assertAlmostEqual(step_off + step_h / 2 + lift, 0.0, places=3, msg="Find step top is not at the find base")
        lip = re.search(r"lip\.CFrame = CFrame\.new\(p\.X \+ sx \* [^,]+,\s*p\.Y\s*([+-])\s*([^,]+),\s*p\.Z\)", g)
        self.assertIsNotNone(lip)
        lip_off = expr_value(g, lip.group(1) + "(" + lip.group(2) + ")")
        lip_h = cs.get("FIND_LIP_HEIGHT", 1.0)
        self.assertAlmostEqual(lip_off + lip_h / 2 + lift, 0.0, places=3, msg="Find lip top is not at the find base")


if __name__ == "__main__":
    unittest.main(verbosity=2)
