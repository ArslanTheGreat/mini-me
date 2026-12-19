"""Pass 54 round 18: Sedge, Ida and Nell face the cutting find row, not the old plaza centre."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for ident in ("well_keeper", "queue_one", "queue_two"):
            r = H.looks()[ident]
            self.assertEqual((r["look_x"], r["look_z"]), (4151, 758), ident)
        self.assertLess(H.facing("well_keeper", 4200, 791), 0.0)

if __name__ == "__main__":
    unittest.main()
