"""Target 1 no flip back and forth at the boundary and no flip on a tiny step."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_tiny_step_no_flip(self) -> None:
        doc = report_text(self)
        spots = spot_by_id()
        a, b = spots["anwe"], spots["coby"]
        met = {"mica": True}
        # find switch point or hold near boundary on each side; tiny 0.01 step must not flip back
        current = None
        flips_seen = 0
        last = None
        for i in range(200):
            t = 0.35 + i * 0.003  # slowly creeping across the middle on anwe side toward coby side
            pos = (a["x"] + (b["x"] - a["x"]) * t, a["y"], a["z"])
            pick = sticky_for(pos, met, current)
            if current is not None and pick["id"] != current:
                flips_seen += 1
                last = (t, current, pick["id"])
            current = pick["id"]
        self.assertEqual(flips_seen, 1)
        self.assertIsNotNone(last)
        # a tiny step right at the flip boundary cannot flip back on the next tick
        t_flip = last[0]
        mid = (a["x"] + (b["x"] - a["x"]) * t_flip, a["y"], a["z"])
        now = sticky_for(mid, met, None)["id"]
        back = sticky_for((mid[0] + 0.01, mid[1], mid[2]), met, now)
        self.assertEqual(back["id"], now)
        fwd = sticky_for((mid[0] - 0.01, mid[1], mid[2]), met, now)
        self.assertEqual(fwd["id"], now)
        self.assertIn("no flip back and forth", doc.lower())
        self.assertIn("no flip on a tiny step", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
