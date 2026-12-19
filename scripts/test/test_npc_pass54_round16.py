"""Pass 54 round 16: no Guidance Sedge hint keeps the stale Deep Well label."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("Guidance"):
            s = H.text(p)
            self.assertNotIn('name = "Sedge", where = "THE DEEP WELL"', s, p)
            self.assertEqual(2, s.count('name = "Sedge", where = "THE PLAZA WELL"'), p)
        for p in H.pair("DeepWell"):
            s = H.text(p)
            self.assertIn("DeepWell.PORTAL = Vector3.new(4240, 0, 800)", s, p)
            self.assertNotIn("4188, 776", s, p)
            self.assertNotIn("4200, 790", s, p)

if __name__ == "__main__":
    unittest.main()
