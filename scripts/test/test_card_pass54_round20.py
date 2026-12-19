"""Pass 54 round 20: mine-zone spot data stays consistent with hints and 14-stud radius while ground zones are fixed."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_mine_data_and_ground_fixed(self) -> None:
        b = zone_bases()
        self.assertEqual(b["cave"], (4000.0, 12.5, 748.0))
        self.assertEqual(b["deep"], (4046.0, -18.0, 770.0))
        self.assertEqual(len([s for s in spots() if s["zone"] == "cave"]), 8)
        self.assertEqual(len([s for s in spots() if s["zone"] == "deep"]), 6)
        self.assertTrue(mine_within_radius())
        # cave and deep groups stay separate groups for the 14-stud radius
        for a in MINE:
            if a["zone"] != "cave":
                continue
            for d in MINE:
                if d["zone"] != "deep":
                    continue
                self.assertGreaterEqual(((a["x"] - d["x"]) ** 2 + (a["z"] - d["z"]) ** 2) ** 0.5, 14.0)
        for s in GROUND:
            self.assertTrue(on_floor(s), s["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
