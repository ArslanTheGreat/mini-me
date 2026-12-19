"""Target 2 prompt settles and stays on one girl while standing still between close finds."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_stand_still_no_flicker(self) -> None:
        doc = report_text(self)
        spots = spot_by_id()
        a, b = spots["anwe"], spots["coby"]
        pos = ((a["x"] + b["x"]) / 2.0, a["y"], (a["z"] + b["z"]) / 2.0)
        met = {"mica": True}
        current = None
        seen = set()
        for tick in range(120):
            # tiny server tick jitter around the midpoint must not switch the prompt
            jitter = ((tick % 3) - 1) * 0.05
            pick = sticky_for((pos[0] + jitter, pos[1], pos[2]), met, current)
            self.assertIsNotNone(pick)
            if current is None:
                current = pick["id"]
            self.assertEqual(pick["id"], current, "tick %d" % tick)
            seen.add(pick["id"])
        self.assertEqual(len(seen), 1)
        self.assertIn(current, ("anwe", "coby"))
        self.assertIn("stand still", doc.lower())
        self.assertIn("settles on one girl", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
