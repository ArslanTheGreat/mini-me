"""Pass 54 round 19: all 29 above-ground spots are reachable within the 14-stud meet radius with no jump."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass54_pin import *

class T(unittest.TestCase):
    def test_meet_radius_reachable(self) -> None:
        src = read(SERVER)
        self.assertIn("local MEET_RADIUS = 14", src)
        self.assertIn("for _, g in ipairs(Roster.placed()) do", src)
        for s in GROUND:
            self.assertTrue(walkable(s), s["id"])
        for s in TREE:
            self.assertTrue(tree_on_route(s), s["id"])
        self.assertEqual(len(ABOVE), 29)


if __name__ == "__main__":
    unittest.main(verbosity=2)
